<?php
declare(strict_types=1);

function respond(array $message): void
{
    header('Content-Type: application/json; charset=utf-8');
    echo json_encode($message, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE);
    exit;
}

function rpcError($id, int $code, string $message): void
{
    respond(['jsonrpc' => '2.0', 'id' => $id, 'error' => ['code' => $code, 'message' => $message]]);
}

header('Cache-Control: no-store');
$origin = $_SERVER['HTTP_ORIGIN'] ?? '';
$expectedOrigin = 'https://' . ($_SERVER['SERVER_NAME'] ?? '');
if ($origin !== '' && !in_array($origin, ['https://diafootcare.com', $expectedOrigin], true)) {
    http_response_code(403);
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Allow: POST');
    http_response_code(405);
    exit;
}
if (strtolower(trim(explode(';', $_SERVER['CONTENT_TYPE'] ?? '')[0])) !== 'application/json') {
    http_response_code(415);
    exit;
}
$body = file_get_contents('php://input', false, null, 0, 65537);
if ($body === false || strlen($body) > 65536) {
    http_response_code(413);
    exit;
}
$request = json_decode($body);
if (json_last_error() !== JSON_ERROR_NONE) {
    rpcError(null, -32700, 'Parse error');
}
if (!is_object($request) || ($request->jsonrpc ?? '') !== '2.0' || !is_string($request->method ?? null)) {
    rpcError(null, -32600, 'Invalid request');
}
if (!property_exists($request, 'id')) {
    http_response_code(202);
    exit;
}
$id = $request->id;
if (!is_int($id) && !is_string($id)) {
    rpcError(null, -32600, 'Invalid request ID');
}
$card = json_decode(file_get_contents(__DIR__ . '/.well-known/mcp/server-card.json'), true);
$versions = ['2025-06-18', '2025-11-25'];
$protocolHeader = $_SERVER['HTTP_MCP_PROTOCOL_VERSION'] ?? $card['protocolVersion'];
if (!in_array($protocolHeader, $versions, true)) {
    http_response_code(400);
    rpcError($id, -32600, 'Unsupported MCP protocol version');
}
$params = $request->params ?? (object) [];
if (!is_object($params)) {
    rpcError($id, -32602, 'Invalid params');
}
switch ($request->method) {
    case 'initialize':
        $requestedVersion = $params->protocolVersion ?? null;
        if (!is_string($requestedVersion)) {
            rpcError($id, -32602, 'protocolVersion is required');
        }
        $result = [
            'protocolVersion' => in_array($requestedVersion, $versions, true) ? $requestedVersion : $card['protocolVersion'],
            'serverInfo' => $card['serverInfo'],
            'capabilities' => ['resources' => new stdClass()],
        ];
        break;
    case 'ping':
        $result = new stdClass();
        break;
    case 'resources/list':
        $result = ['resources' => $card['resources']];
        break;
    case 'resources/read':
        $files = [
            'https://diafootcare.com/home.md' => ['home.md', 'text/markdown'],
            'https://diafootcare.com/llms.txt' => ['llms.txt', 'text/plain'],
        ];
        $uri = $params->uri ?? null;
        if (!is_string($uri) || !isset($files[$uri])) {
            rpcError($id, -32002, 'Resource not found');
        }
        [$file, $mimeType] = $files[$uri];
        $contents = file_get_contents(__DIR__ . '/' . $file);
        if ($contents === false) {
            rpcError($id, -32603, 'Resource unavailable');
        }
        $result = ['contents' => [['uri' => $uri, 'mimeType' => $mimeType, 'text' => $contents]]];
        break;
    case 'resources/templates/list':
        $result = ['resourceTemplates' => []];
        break;
    default:
        rpcError($id, -32601, 'Method not found');
}
respond(['jsonrpc' => '2.0', 'id' => $id, 'result' => $result]);
