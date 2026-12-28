# Requirements

| ID | Requirement | Pass test |
|----|-------------|-----------|
| R1 | A student can type a question on a web page. | Empty input shows a message. Questions longer than 300 letters are refused. |
| R2 | A college-related question covered by the FAQ is answered using the approved FAQ, and the FAQ heading is shown. | "When does the library open?" shows the approved library timing and its heading. |
| R3 | An unrelated or unsupported question receives a safe unknown reply. | "Who won the cricket match?" gets "I do not know. Please contact the office." |
| R4 | If the AI cannot be used, the app shows the FAQ text itself. | Remove the API key: the FAQ text still appears. |
| R5 | The API key is never in code or on GitHub. | Search the repository and confirm no API key is exposed. |
| R6 | A health page shows the app is running. | /health returns status ok. |

## User stories

- As a student, I want quick answers so that I need not visit the office.
- As office staff, I want answers about college rules to come only from our approved FAQ so that rules stay correct.
- As a student, I want to see the source so that I can trust the answer.

Approved by: Shanmugapriya M 
Date: 28-12-2026