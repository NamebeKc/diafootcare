# DiaFootCare blog editorial guide

## Research priorities

The initial targets reflect UK search intent, recurring topics in NHS and Diabetes UK results, and service relevance in Medway. Public results confirm topic relevance. Monthly volumes, competition scores and ranking performance require verified Search Console, Keyword Planner or another dataset. The order is an editorial priority.

| Priority | Search target | Intent | Evidence and page angle |
| --- | --- | --- | --- |
| 1 | diabetic foot care | Prevention | [Diabetes UK](https://www.diabetes.org.uk/about-diabetes/looking-after-diabetes/complications/feet/taking-care-of-your-feet) answers daily-care questions. Publish a practical check routine. |
| 2 | diabetic foot assessment | Appointment preparation | [NICE NG19](https://www.nice.org.uk/guidance/ng19/chapter/recommendations) defines screening and risk factors. Explain what patients can expect. |
| 3 | diabetic foot ulcer symptoms | Urgent information | [NICE patient guidance](https://www.nice.org.uk/guidance/ng19/ifp/chapter/Diabetic-foot-problems-the-care-you-should-expect) explains ulcer risks. Prioritise urgent action and avoid booking-first calls to action. |
| 4 | diabetic neuropathy feet symptoms | Symptoms | [NHS](https://www.nhs.uk/conditions/peripheral-neuropathy/) and [Diabetes UK](https://www.diabetes.org.uk/about-diabetes/looking-after-diabetes/complications/nerves-neuropathy) cover pain and loss of feeling. Focus on what foot changes to report. |
| 5 | shoes for diabetic feet | Practical prevention | [Diabetes UK](https://www.diabetes.org.uk/about-diabetes/looking-after-diabetes/complications/feet/taking-care-of-your-feet) covers fit and daily checks. Offer a footwear checklist. |
| 6 | ingrown toenail treatment | Treatment options | [NHS](https://www.nhs.uk/conditions/ingrown-toenail/) covers treatment and when to see a GP. Explain assessment and the local service. |
| 7 | fungal toenail treatment | Nail symptoms and options | [NHS](https://www.nhs.uk/conditions/fungal-nail-infection/) covers symptoms, assessment and treatment time. Focus on changes that warrant advice. |
| 8 | corns and calluses treatment | Foot pressure and care | [NHS](https://www.nhs.uk/conditions/corns-and-calluses/) distinguishes both and flags diabetes precautions. Explain pressure and footwear. |
| 9 | heel pain plantar fasciitis | Foot and ankle pain | [NHS](https://www.nhs.uk/conditions/plantar-fasciitis/) addresses typical symptoms. Explain a biomechanics assessment and when to seek care. |
| 10 | podiatrist home visit Medway | Local booking | Local results already describe Medway home visits. Differentiate with the actual coverage, fees and booking process. |

Internal links connect guides to related articles and site services. Outbound citations point to clinical sources. Inbound backlinks require another site to choose to link, such as a relevant local directory or a professional partner. This repository does not create inbound backlinks.

## Email submission

Staff can [email an article draft to the clinic](mailto:info@diafootcare.com?subject=Blog%20draft%20for%20review). Use the subject **Blog draft — topic** and include:

- Proposed title and who the article is for.
- Body copy with suggested subheadings.
- Source URLs and the role of any contributor.
- Any image, its origin, usage permission and suggested alt text.

Keep patient names, records and identifiable images out of submissions. The designated clinic editor checks the sender and content, obtains clinical review, and handles approval in GitHub. Email starts the editorial workflow. Publication happens when the approved change reaches the deployment branch.

## Publishing

1. Add the approved article to `editorial/articles.txt`. Keep the header, section and question layout used by existing entries. Add approved source URLs to the generator as needed.
2. Run `python editorial/build-blog.py` from the repo root. Commit the source, generated pages and updated sitemap together.
3. Review the pull request and verify the staging page. Record the clinician's name and review date only with their approval and after they review the copy.
4. When the production domain serves this project, confirm indexability and canonical URLs. Submit `https://diafootcare.com/sitemap.xml` in Search Console and monitor UK queries, impressions, clicks and indexing.

An automated email-to-draft route would require a connected inbox or inbound-mail service and sender verification. It should create a private draft for review. The current static hosting setup uses the clinic inbox and manual editorial approval.
