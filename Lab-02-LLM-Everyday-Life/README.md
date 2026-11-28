# Lab 02: AI in Everyday Challenges

## Laboratory Session

**Lab 02: LLMs in Everyday Life.** Using an LLM as a product-development partner to solve an everyday student challenge.

## Objective

To apply an LLM to a real problem faced by university students, and to practise critical thinking, problem solving and creativity along the way. The challenge assigned was **Group 8: The Budget-Challenged Student**, which asks for a product that helps students understand, control and manage their spending. The activity was completed as a pair; each member keeps their own portfolio repository.

## Tasks and Implementation

- **Pair activity files:** [`group-activity/`](group-activity/) ([group members](group-activity/group-members.md), [activity outcomes](group-activity/activity-outcomes.md), [discussion summary](group-activity/discussion-summary.md))
- **Final presentation:** [`SpendSense-presentation.pdf`](SpendSense-presentation.pdf)
- **Evidence:** [`screenshots/`](screenshots/)

| # | Lab requirement | What was done |
|---|-----------------|---------------|
| 1 | Problem research | Asked the LLM to act as a UX researcher and list the top 10 spending problems of university students in Sri Lanka and why existing apps do not solve them |
| 2 | Product concept | Asked for 6 AI product ideas with the role of AI and feasibility, then combined the best ones into one app |
| 3 | Critique | Asked the LLM for the weaknesses of the chosen idea and changed the plan based on its answer |
| 4 | Target user | Generated a persona, Nethmi Perera, a 2nd-year student on a monthly allowance, and a one-day user journey |
| 5 | Name | Asked for 10 names with taglines, then chose **SpendSense** as our own name |
| 6 | Key features | Defined five features: voice and receipt logging, auto-categorising, a daily "safe to spend" amount, an AI chat and savings challenges |
| 7 | Visual prototype / mock-up | Drafted five app screens with an AI design tool, then reviewed and edited them |
| 8 | Final presentation | Prepared a 7-slide presentation covering the problem, the product, the development process and how the LLM was used |

## Results and Evidence

**Product: SpendSense.** An AI mobile app that tracks student spending with little effort. It collects spending from voice notes, receipts and bank SMS, sorts each expense into a category and shows one number every day: how much the student can safely spend today.

**Target user:** Sri Lankan undergraduates aged 18 to 25 who live on a monthly allowance and mostly pay in cash.

**Mock-up screens:**

| Home | Insights | Add expense | Ask AI | Challenges |
|:---:|:---:|:---:|:---:|:---:|
| <img src="screenshots/mockup-01-home.png" width="150"> | <img src="screenshots/mockup-02-insights.png" width="150"> | <img src="screenshots/mockup-03-add-expense.png" width="150"> | <img src="screenshots/mockup-04-ai-chat.png" width="150"> | <img src="screenshots/mockup-05-challenges.png" width="150"> |

**LLM conversation evidence:**

| Step | Prompt focus | Evidence |
|------|--------------|----------|
| 1. Problem research | Top 10 student spending problems and why current apps fail | [Screenshot](screenshots/01-problem-research.png) |
| 2. Idea generation | 6 product ideas with the role of AI and feasibility | [Screenshot](screenshots/02-idea-generation.png) |
| 3. Idea critique | Weaknesses of the chosen idea and fixes | [Screenshot](screenshots/03-idea-critique.png) |
| 4. Persona | User persona and a one-day journey | [Screenshot](screenshots/04-persona.png) |
| 5. Naming | 10 names with taglines | [Screenshot](screenshots/05-naming.png) |

## Observations

- **Prompts worked best with context.** Answers became specific once the prompts mentioned Sri Lanka, Mahapola and cash payments.
- **The LLM treated its own research as unverified.** It stated that its problem list was based on known patterns and not on interviews, so each problem is a hypothesis to test with real students.
- **The critique changed the idea.** It showed that the first idea had too many features for a first version, that Google Play restricts SMS access, that cash spending would still be missed and that a wrong daily amount would make students lose trust. As a result, the core became quick logging, categories and the safe-to-spend amount, with chat and challenges added next.
- **The final decisions were made by the pair.** Combining several ideas into one app, focusing on a single daily number and choosing the name SpendSense were not taken directly from the LLM's suggestions.
- **Limitation:** the mock-up is a set of static screens. The AI features (voice logging, categorising and the forecast) are described in the design but not built.

## Learning Outcomes

- Used an LLM step by step as a product-development partner: research, ideas, critique, persona and naming.
- Checked the LLM's answers against the team's own experience before accepting them.
- Turned a critique into concrete product decisions.
- Explained a product and its development process in a short presentation.
- Worked with a partner while keeping an individual portfolio repository.