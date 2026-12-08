<?php
declare(strict_types=1);

$preferences = ['text/html' => [-1, 0.0], 'text/markdown' => [-1, 0.0]];
foreach (explode(',', $_SERVER['HTTP_ACCEPT'] ?? '') as $entry) {
    [$type, $parameters] = array_pad(explode(';', trim($entry), 2), 2, '');
    $type = strtolower(trim($type));
    $quality = preg_match('/(?:^|;)\s*q\s*=\s*(0(?:\.\d{0,3})?|1(?:\.0{0,3})?)\s*(?:;|$)/i', $parameters, $match)
        ? (float) $match[1] : 1.0;
    foreach ($preferences as $candidate => [$specificity]) {
        $rank = $type === $candidate ? 2 : ($type === 'text/*' ? 1 : ($type === '*/*' ? 0 : -1));
        if ($rank >= 0 && $rank >= $specificity) {
            $preferences[$candidate] = [$rank, $quality];
        }
    }
}
$markdown = $preferences['text/markdown'][0] === 2
    && $preferences['text/markdown'][1] > 0
    && $preferences['text/markdown'][1] >= $preferences['text/html'][1];
header('Vary: Accept');
header('Cache-Control: no-store');
header('Link: </llms.txt>; rel="describedby"; type="text/plain", </home.md>; rel="alternate"; type="text/markdown"');
header('Content-Type: ' . ($markdown ? 'text/markdown' : 'text/html') . '; charset=utf-8');
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'HEAD') {
    readfile(__DIR__ . ($markdown ? '/home.md' : '/index.html'));
}
