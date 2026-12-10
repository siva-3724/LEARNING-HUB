"""
Professional Non-Technical Courses Dataset (8 complete courses)
Covers Communication, Project Management, Digital Marketing, Design & UX,
Finance & Business, Leadership, Productivity, and Product Management.
Each course includes 3 structured lessons and 2 auto-graded quizzes.
"""


def get_non_technical_courses():
    """Return 8 complete non-technical courses with practical lessons and quizzes."""
    return [
        # 1. Business Communication (Free)
        {
            "title": "Business Communication & Executive Presentation Skills",
            "category": "Communication",
            "course_type": "non_technical",
            "level": "Beginner",
            "price": 0.0,
            "instructor_email": "sarah.jenkins@learnhub.com",
            "description": "Master persuasive stakeholder writing, structured executive briefings, active listening, and confident presentation storytelling for high-impact workplace communication.",
            "lessons": [
                {
                    "title": "1. The Pyramid Principle: Structuring Executive Messages",
                    "video_url": "",
                    "content": """# The Pyramid Principle: Structuring Executive Messages

Busy decision-makers rarely have time to read chronological background before finding out what you need. The **Pyramid Principle** (pioneered by Barbara Minto) teaches you to lead with the conclusion first, then support it with logical pillars.

---

### 1. Bottom-Line Up Front (BLUF)

Instead of burying your recommendation at the bottom of an email, follow the **S-C-Q-A** framework:
- **Situation**: The shared context everyone agrees on.
- **Complication**: The change, risk, or bottleneck that triggered action.
- **Question**: The implicit question leadership is asking.
- **Answer**: Your clear recommendation right at the top.

---

### 2. Example: Rewriting a Weak Status Update

**Before (Buried Lead):**
> Hi team, over the last three weeks we reviewed vendor quotes and noticed support response times slowed down. After four meetings we think switching to Vendor B might save money. Let me know what you think.

**After (Executive BLUF):**
> **Recommendation:** Approve migrating our support desk to Vendor B by May 15 to cut ticket wait times by 40% and save $18,000/year.
> - **Customer Impact:** Average response drops from 6 hours to 45 minutes.
> - **Cost Savings:** Annual contract drops from $54,000 to $36,000.
> - **Next Step:** Need sign-off by Friday to lock Q2 onboarding.

---

### 3. Action Checklist
- Keep executive emails under **150 words** when seeking a decision.
- Bold the **asked action** and **deadline** in the first two lines.
- Group supporting points into **3 mutually exclusive, collectively exhaustive (MECE)** bullets."""
                },
                {
                    "title": "2. High-Impact Storytelling & Slide Design",
                    "video_url": "",
                    "content": """# High-Impact Storytelling & Slide Design

A presentation is not a printed document—slides exist to reinforce your spoken narrative, not compete with it.

---

### 1. Action Titles Over Topic Labels

Never title a slide *"Q3 Revenue Overview"*. Write the takeaway directly in the headline:
- **Weak:** `Customer Retention Metrics`
- **Strong:** `Enterprise Retention Reached 94% After Onboarding Redesign`

---

### 2. The 1-Idea-Per-Slide Rule

- Limit each slide to **one core visual or comparison**.
- Use a **3-act arc** for business decks:
  - **Act 1 — Context & Opportunity:** Why this matters now.
  - **Act 2 — Evidence & Options:** Data, trade-offs, and evaluated alternatives.
  - **Act 3 — Decision & Roadmap:** Clear owners, milestones, and risks.

---

### 3. Handling Tough Q&A Gracefully
- **Pause for 2 seconds** before answering to avoid defensive reactions.
- **Bridge back to data:** *"That's an important concern. Based on our pilot across 120 accounts..."*
- **Own unknowns:** *"I don't have the exact regional split handy—I will share it by 4 PM today."*"""
                },
                {
                    "title": "3. Active Listening, Feedback & Difficult Conversations",
                    "video_url": "",
                    "content": """# Active Listening, Feedback & Difficult Conversations

Great communicators spend more energy aligning expectations than winning arguments.

---

### 1. The SBI Feedback Model
Deliver constructive feedback objectively without triggering defensiveness:
- **Situation:** Anchor the exact time and setting (*"During yesterday's client demo..."*).
- **Behavior:** Describe observable actions, not personality (*"...when the scope question came up, we interrupted twice before finishing the timeline."*).
- **Impact:** Explain the measurable outcome (*"The client looked hesitant to commit to Phase 2."*).

---

### 2. Calibrated Alignment Questions
- *"What does success look like for your team at the end of this quarter?"*
- *"Which constraint matters most right now—speed, budget, or scope?"*
- *"Did I capture your concern accurately, or did I miss anything?"*"""
                }
            ],
            "quizzes": [
                {
                    "title": "BLUF & Pyramid Principle Quiz",
                    "question": "According to the Pyramid Principle and BLUF (Bottom-Line Up Front) framework, what should appear first in an executive decision email?",
                    "option_a": "A chronological history of every meeting held so far",
                    "option_b": "The core recommendation and requested decision",
                    "option_c": "An appendix of raw spreadsheet tables",
                    "option_d": "Open-ended brainstorming questions",
                    "correct_option": "B",
                    "explanation": "BLUF places the recommendation and requested decision at the very top so busy stakeholders grasp the purpose immediately before reading supporting evidence."
                },
                {
                    "title": "SBI Feedback Model Quiz",
                    "question": "In the SBI feedback framework (Situation-Behavior-Impact), what does the 'Behavior' component focus on?",
                    "option_a": "Assumptions about the person's attitude or intent",
                    "option_b": "Specific, observable actions without personal judgment",
                    "option_c": "Comparing the employee to other team members",
                    "option_d": "Annual compensation adjustments",
                    "correct_option": "B",
                    "explanation": "Focusing strictly on observable behavior keeps feedback objective, actionable, and free from personal attacks."
                }
            ]
        },

        # 2. Project Management & Agile Leadership (Paid)
        {
            "title": "Project Management & Agile Leadership (Scrum, Kanban & Delivery)",
            "category": "Project Management",
            "course_type": "non_technical",
            "level": "Intermediate",
            "price": 39.99,
            "instructor_email": "alex.rivera@learnhub.com",
            "description": "Learn how to plan roadmaps, run Scrum ceremonies, manage Kanban WIP limits, mitigate delivery risks, and align cross-functional teams from kickoff to launch.",
            "lessons": [
                {
                    "title": "1. Project Charter, Scope & Stakeholder RACI Matrix",
                    "video_url": "",
                    "content": """# Project Charter, Scope & Stakeholder RACI Matrix

Most project failures happen during kickoff—when scope, success criteria, and decision ownership are left ambiguous.

---

### 1. Defining the Triple Constraint
Every project balances three interdependent levers:
- **Scope:** What is explicitly **In Scope** and **Out of Scope**.
- **Schedule:** Hard external deadlines vs. flexible target milestones.
- **Budget & Capacity:** Team hours, vendor costs, and tooling expenses.

---

### 2. Clarifying Ownership with RACI
Assign clear accountability for every major deliverable:
- **R — Responsible:** The person doing the execution work.
- **A — Accountable:** The single owner with final sign-off authority (only one per task!).
- **C — Consulted:** Subject-matter experts providing two-way input before decisions.
- **I — Informed:** Stakeholders kept updated on milestones and outcomes.

---

### 3. Kickoff One-Pager Checklist
- Problem statement & business objective (KPI target)
- Key milestones and target launch date
- Top 3 risks with pre-assigned mitigation owners"""
                },
                {
                    "title": "2. Scrum Ceremonies, Sprint Planning & Kanban Flow",
                    "video_url": "",
                    "content": """# Scrum Ceremonies, Sprint Planning & Kanban Flow

Choose the delivery cadence that matches your team's work pattern.

---

### 1. Scrum Cadence (Fixed 1–2 Week Sprints)
- **Sprint Planning:** Commit to a clear Sprint Goal based on historical velocity.
- **Daily Standup (15 mins max):** Focus on blockers and sprint goal progress—not status reporting to a manager.
- **Sprint Review:** Demo completed increments to stakeholders and gather feedback.
- **Retrospective:** Inspect team workflow and commit to 1–2 concrete process improvements.

---

### 2. Kanban & Work-In-Progress (WIP) Limits
- Visualize every stage: `Backlog -> Ready -> In Progress -> Review -> Done`.
- **Stop starting, start finishing:** Capping `In Progress` items (e.g., max 3 items for a 4-person team) exposes bottlenecks early and cuts cycle time dramatically."""
                },
                {
                    "title": "3. Risk Registers, RAID Logs & Scope Creep Control",
                    "video_url": "",
                    "content": """# Risk Registers, RAID Logs & Scope Creep Control

Proactive project managers track uncertainty before it becomes an emergency.

---

### 1. Maintaining a Living RAID Log
- **Risks:** Potential future problems scored by *Probability x Impact*.
- **Assumptions:** Beliefs treated as true until validated (e.g., *"Legal review takes 5 business days"*).
- **Issues:** Active problems already impacting delivery that need immediate resolution.
- **Dependencies:** External deliverables or vendor approvals blocking your critical path.

---

### 2. Handling Mid-Sprint Scope Requests
Never say *"Yes"* silently. Use a trade-off conversation:
- *"We can add Feature X to this release, which means either pushing the launch by 5 days or moving Feature Y to the next sprint. Which trade-off do you prefer?"*"""
                }
            ],
            "quizzes": [
                {
                    "title": "RACI Ownership Matrix Quiz",
                    "question": "In a RACI responsibility assignment matrix, how many people should be designated as 'Accountable' (A) for a single deliverable?",
                    "option_a": "As many stakeholders as possible",
                    "option_b": "Exactly one person with final sign-off authority",
                    "option_c": "Zero, because teams are self-organizing",
                    "option_d": "Only external clients",
                    "correct_option": "B",
                    "explanation": "Having a single Accountable (A) owner prevents diffusion of responsibility and ensures clear final approval on every deliverable."
                },
                {
                    "title": "Kanban WIP Limits Quiz",
                    "question": "What is the primary benefit of setting Work-In-Progress (WIP) limits on a Kanban board?",
                    "option_a": "It forces team members to multitask on more tickets simultaneously",
                    "option_b": "It exposes workflow bottlenecks and reduces cycle time by encouraging completion before starting new work",
                    "option_c": "It eliminates the need for stakeholder reviews",
                    "option_d": "It automatically increases project budgets",
                    "correct_option": "B",
                    "explanation": "WIP limits prevent half-finished work from piling up, highlight blocked stages immediately, and speed up end-to-end delivery."
                }
            ]
        },

        # 3. Digital Marketing & SEO (Free)
        {
            "title": "Digital Marketing, SEO Strategy & Growth Analytics",
            "category": "Digital Marketing",
            "course_type": "non_technical",
            "level": "Beginner",
            "price": 0.0,
            "instructor_email": "maya.patel@learnhub.com",
            "description": "Build full-funnel acquisition campaigns covering customer personas, search engine optimization (SEO), high-converting copywriting, email lifecycle flows, and ROI metrics.",
            "lessons": [
                {
                    "title": "1. Ideal Customer Profiles (ICP) & Full-Funnel Positioning",
                    "video_url": "",
                    "content": """# Ideal Customer Profiles (ICP) & Full-Funnel Positioning

Effective marketing starts with deep empathy for the customer's problem—not shouting product features at everyone.

---

### 1. Defining Your Value Proposition
Structure your core messaging clearly:
- **For** [target customer]
- **Who struggles with** [specific pain point]
- **Our product is** [category]
- **That delivers** [measurable outcome]
- **Unlike** [current alternative].

---

### 2. Mapping the AARRR Growth Funnel
- **Awareness / Acquisition:** How prospects discover you (SEO, social, partnerships, paid ads).
- **Activation:** Their first meaningful "Aha!" experience.
- **Retention:** Repeat engagement and ongoing value delivery.
- **Revenue:** Conversion from free trial or lead to paying customer.
- **Referral:** Word-of-mouth advocacy and case studies."""
                },
                {
                    "title": "2. Content Strategy, Keyword Intent & On-Page SEO",
                    "video_url": "",
                    "content": """# Content Strategy, Keyword Intent & On-Page SEO

Search visibility depends on matching **search intent** with clear, authoritative content.

---

### 1. Understanding Search Intent Categories
- **Informational:** *"How to build a weekly study schedule"* -> Guides, tutorials, checklists.
- **Commercial Investigation:** *"Best online learning platforms compared"* -> Comparisons, reviews.
- **Transactional:** *"Enroll in Python certification course"* -> Landing & checkout pages.

---

### 2. On-Page SEO Essentials
- Craft compelling `<title>` tags (50–60 chars) with the primary keyword near the front.
- Use clean `H1` -> `H2` -> `H3` content hierarchy for scannability.
- Write benefit-driven meta descriptions (140–155 chars) to lift click-through rate (CTR).
- Build topic clusters with helpful internal links between related guides."""
                },
                {
                    "title": "3. Campaign Analytics: CAC, LTV, Conversion Rate & A/B Tests",
                    "video_url": "",
                    "content": """# Campaign Analytics: CAC, LTV & Conversion Optimization

Measure what drives sustainable growth rather than vanity impressions.

---

### 1. Core Marketing Unit Economics
- **CTR (Click-Through Rate):** `Clicks / Impressions` — measures ad/headline relevance.
- **CVR (Conversion Rate):** `Conversions / Visitors` — measures landing page clarity.
- **CAC (Customer Acquisition Cost):** `Total Sales & Marketing Spend / New Customers Acquired`.
- **LTV (Lifetime Value):** Total gross margin earned from an average customer over their relationship.
- **Healthy Benchmark:** Aim for an **LTV : CAC ratio of 3:1 or higher**.

---

### 2. Disciplined A/B Testing
- Change **one major hypothesis at a time** (e.g., CTA copy or hero value proposition).
- Wait for sufficient sample size before declaring a winner."""
                }
            ],
            "quizzes": [
                {
                    "title": "Marketing Unit Economics Quiz",
                    "question": "If a company spends $6,000 on a campaign and acquires 60 new paying customers, what is the Customer Acquisition Cost (CAC)?",
                    "option_a": "$10",
                    "option_b": "$100",
                    "option_c": "$600",
                    "option_d": "$360",
                    "correct_option": "B",
                    "explanation": "CAC is calculated as Total Acquisition Spend ($6,000) divided by New Customers Acquired (60), which equals $100 per customer."
                },
                {
                    "title": "Search Intent Alignment Quiz",
                    "question": "A user searches 'best project management tools for small agencies'. Which type of search intent does this represent?",
                    "option_a": "Navigational intent",
                    "option_b": "Commercial investigation intent",
                    "option_c": "Purely transactional checkout intent",
                    "option_d": "Offline local intent",
                    "correct_option": "B",
                    "explanation": "Comparison queries with words like 'best', 'vs', or 'reviews' indicate commercial investigation where users are evaluating options before buying."
                }
            ]
        },

        # 4. UI/UX Design Thinking (Paid)
        {
            "title": "UI/UX Design Thinking & Human-Centered Product Strategy",
            "category": "Design & UX",
            "course_type": "non_technical",
            "level": "Beginner",
            "price": 44.99,
            "instructor_email": "alex.rivera@learnhub.com",
            "description": "Design intuitive user experiences from user interviews and journey mapping to wireframing, visual hierarchy, accessibility heuristics, and usability testing.",
            "lessons": [
                {
                    "title": "1. The 5-Stage Design Thinking Process & User Research",
                    "video_url": "",
                    "content": """# The 5-Stage Design Thinking Process & User Research

Great products solve real human friction rather than adding features nobody asked for.

---

### 1. Five Iterative Phases
1. **Empathize:** Observe users in their real environment and run open-ended interviews.
2. **Define:** Synthesize findings into a sharp Point-of-View problem statement.
3. **Ideate:** Sketch broad solution concepts before locking into one UI.
4. **Prototype:** Build low-fidelity clickable flows quickly.
5. **Test:** Watch real users attempt tasks without coaching them.

---

### 2. Asking Non-Leading Interview Questions
- **Avoid:** *"Would you use a dark-mode dashboard with AI alerts?"* (hypothetical bias).
- **Ask:** *"Walk me through the last time you missed a deadline—what tools were open on your screen?"*"""
                },
                {
                    "title": "2. Visual Hierarchy, Layout Grids & Jakob's Usability Heuristics",
                    "video_url": "",
                    "content": """# Visual Hierarchy & Usability Heuristics

Users scan interfaces in milliseconds—visual hierarchy guides their eyes to the most important action effortlessly.

---

### 1. Four Pillars of Visual Hierarchy
- **Scale & Weight:** Headings clearly outweigh body copy and metadata.
- **Contrast & Color:** Reserve primary brand color for the main Call-To-Action (CTA).
- **Spacing & Grouping (Law of Proximity):** Related items sit close together; unrelated sections get generous whitespace.
- **Consistency:** Buttons, icons, and labels behave identically across every screen.

---

### 2. Core Usability Heuristics
- **Visibility of system status:** Always confirm actions (loading spinners, toast alerts, saved badges).
- **Error prevention:** Disable invalid submits or validate inputs inline before submission.
- **Accessibility (WCAG):** Maintain at least **4.5:1 color contrast** for body text and clear focus indicators."""
                },
                {
                    "title": "3. Running Unbiased Usability Tests & Iterating",
                    "video_url": "",
                    "content": """# Running Unbiased Usability Tests & Iterating

Testing with **5 representative users** uncovers roughly 85% of major usability bottlenecks.

---

### 1. Writing Task Scenarios
Give participants realistic goals without giving away UI labels:
- **Bad:** *"Click on 'Browse Catalog' and filter by 'Beginner'."*
- **Good:** *"Imagine you are new to marketing and want to find a free introductory course. Show me how you would find one."*

---

### 2. Observing Silently
- Encourage participants to **think aloud** while navigating.
- Resist jumping in to rescue them—moments of hesitation reveal exactly where copy, layout, or affordances need simplification."""
                }
            ],
            "quizzes": [
                {
                    "title": "User Interview Best Practices Quiz",
                    "question": "Which interview question produces the most reliable insight during UX discovery research?",
                    "option_a": "'Do you like our new blue button design?'",
                    "option_b": "'Would you pay $20/month if we added this feature next year?'",
                    "option_c": "'Walk me through the last time you completed this task and where you got stuck.'",
                    "option_d": "'Don't you agree that this menu is much cleaner?'",
                    "correct_option": "C",
                    "explanation": "Asking about past actual behavior reveals real workflows and pain points, whereas hypothetical or leading questions produce unreliable compliments."
                },
                {
                    "title": "Usability Testing Sample Size Quiz",
                    "question": "Why do UX researchers frequently test prototypes in rounds of 5 users rather than waiting for 50 users in a single round?",
                    "option_a": "5 users typically uncover ~85% of major usability issues, enabling rapid fix-and-retest iterations",
                    "option_b": "Because 6 or more users cannot use a prototype",
                    "option_c": "Because visual contrast only matters for 5 people",
                    "option_d": "To avoid fixing any discovered issues",
                    "correct_option": "A",
                    "explanation": "Testing with 5 users per iteration rapidly surfaces most usability flaws so teams can refine the design and validate improvements in subsequent small rounds."
                }
            ]
        },

        # 5. Financial Literacy & Business Finance (Free)
        {
            "title": "Financial Literacy, Budgeting & Corporate Finance Essentials",
            "category": "Finance & Business",
            "course_type": "non_technical",
            "level": "Beginner",
            "price": 0.0,
            "instructor_email": "sarah.jenkins@learnhub.com",
            "description": "Understand P&L statements, cash flow vs. profit, unit economics, personal & departmental budgeting, and smart capital allocation decisions without jargon.",
            "lessons": [
                {
                    "title": "1. Reading the Three Financial Statements (P&L, Balance Sheet, Cash Flow)",
                    "video_url": "",
                    "content": """# Reading the Three Financial Statements

Every healthy organization speaks the language of three core financial reports.

---

### 1. Income Statement (Profit & Loss / P&L)
Measures performance **over a period of time** (month, quarter, year):
- **Revenue (Top Line):** Total sales earned.
- **COGS (Cost of Goods Sold):** Direct costs to deliver the product/service.
- **Gross Profit:** `Revenue - COGS`.
- **Operating Expenses (OpEx):** Salaries, rent, marketing, software.
- **Net Income (Bottom Line):** Profit remaining after expenses, interest, and taxes.

---

### 2. Balance Sheet & Cash Flow Statement
- **Balance Sheet (Snapshot in Time):** `Assets = Liabilities + Equity`.
- **Cash Flow Statement:** Tracks actual cash entering and leaving the bank—because **a profitable company can still run out of cash** if customers pay 90 days late!"""
                },
                {
                    "title": "2. Budgeting Frameworks, Burn Rate & Runway",
                    "video_url": "",
                    "content": """# Budgeting Frameworks, Burn Rate & Runway

Whether managing a household or a department budget, clarity around fixed vs. variable commitments keeps you resilient.

---

### 1. Zero-Based vs. Incremental Budgeting
- **Incremental:** Adjusts last year's budget by +/- 5% (fast, but hides stale costs).
- **Zero-Based:** Every line item must justify its ROI from scratch each cycle.

---

### 2. Startup & Business Runway Math
- **Gross Burn:** Total monthly cash outflows.
- **Net Burn:** `Monthly Cash Outflows - Monthly Cash Inflows`.
- **Cash Runway:** `Current Cash Balance / Monthly Net Burn`.
  - Example: With `$240,000` in the bank and `$20,000/mo` net burn, runway is **12 months**."""
                },
                {
                    "title": "3. Break-Even Analysis, ROI & Compounding Value",
                    "video_url": "",
                    "content": """# Break-Even Analysis & Return on Investment (ROI)

Make confident pricing and investment decisions using simple unit math.

---

### 1. Break-Even Point Formula
- **Contribution Margin per Unit:** `Selling Price - Variable Cost per Unit`.
- **Break-Even Units:** `Fixed Costs / Contribution Margin per Unit`.
  - Example: If fixed event costs are `$5,000`, ticket price is `$100`, and variable catering is `$50/person`, contribution margin is `$50` -> break-even is **100 attendees**.

---

### 2. Evaluating Project ROI
- `ROI (%) = ((Net Gain - Cost of Investment) / Cost of Investment) * 100`.
- Always compare ROI against the **payback period** and alternative uses of capital."""
                }
            ],
            "quizzes": [
                {
                    "title": "Cash Flow vs. Profit Quiz",
                    "question": "Why can a fast-growing business show strong Net Profit on its Income Statement yet still face a cash crisis?",
                    "option_a": "Because Revenue is recorded when earned, while customers may pay invoices months later while bills are due now",
                    "option_b": "Because Balance Sheets never include cash",
                    "option_c": "Because Net Profit always equals bank balance",
                    "option_d": "Because Gross Profit excludes Revenue",
                    "correct_option": "A",
                    "explanation": "Accrual accounting recognizes revenue when earned rather than when cash arrives, making Cash Flow Statement monitoring critical."
                },
                {
                    "title": "Break-Even Volume Quiz",
                    "question": "A workshop has $3,000 in fixed venue costs, charges $150 per ticket, and incurs $50 in variable materials per attendee. How many tickets must sell to break even?",
                    "option_a": "20 tickets",
                    "option_b": "30 tickets",
                    "option_c": "45 tickets",
                    "option_d": "60 tickets",
                    "correct_option": "B",
                    "explanation": "Contribution margin per ticket is $150 - $50 = $100. Dividing $3,000 fixed costs by $100 gives 30 tickets to break even."
                }
            ]
        },

        # 6. Leadership & Emotional Intelligence (Paid)
        {
            "title": "Leadership, Emotional Intelligence & Team Management",
            "category": "Leadership",
            "course_type": "non_technical",
            "level": "Intermediate",
            "price": 49.99,
            "instructor_email": "maya.patel@learnhub.com",
            "description": "Transition from individual contributor to inspiring leader. Learn situational leadership, psychological safety, effective 1-on-1 coaching, delegation, and conflict resolution.",
            "lessons": [
                {
                    "title": "1. Emotional Intelligence (EQ) & Psychological Safety",
                    "video_url": "",
                    "content": """# Emotional Intelligence (EQ) & Psychological Safety

High-performing teams share one standout trait: **psychological safety**—the shared belief that people can ask questions, admit mistakes, and share ideas without fear of humiliation.

---

### 1. The Four Pillars of Emotional Intelligence
1. **Self-Awareness:** Recognizing your stress triggers and blind spots before reacting.
2. **Self-Regulation:** Staying composed and deliberate under deadline pressure.
3. **Social Awareness (Empathy):** Reading team morale and unspoken concerns.
4. **Relationship Management:** Inspiring trust, resolving friction, and coaching growth.

---

### 2. Leader Behaviors That Build Safety
- Model fallibility openly: *"I missed that edge case—thank you for catching it."*
- Replace blame (*"Who broke this?"*) with curiosity (*"What process gap allowed this?"*)."""
                },
                {
                    "title": "2. Running Meaningful 1-on-1s & Effective Delegation",
                    "video_url": "",
                    "content": """# Running Meaningful 1-on-1s & Effective Delegation

Your 1-on-1 meeting belongs to your direct report—not your status-update checklist.

---

### 1. High-Leverage 1-on-1 Agenda
- **Energy & Blockers:** *"What energized you this week, and what slowed you down?"*
- **Coaching & Priorities:** *"Where would a second perspective help most?"*
- **Career Growth:** Review skill goals at least once a month, not just at annual review time.

---

### 2. Delegating Outcomes, Not Micromanagement
- Clearly define **what success looks like**, **guardrails/budget**, and **check-in cadence**.
- Let the owner decide **how** to execute so they build real ownership and judgment."""
                },
                {
                    "title": "3. Navigating Team Conflict & Motivating Through Change",
                    "video_url": "",
                    "content": """# Navigating Team Conflict & Motivating Through Change

Healthy teams experience productive debate over ideas; unhealthy teams let interpersonal friction fester.

---

### 1. Interest-Based Conflict Resolution
- Separate **positions** (*"I want deadline X"*) from **underlying interests** (*"I need enough time to protect quality"*).
- Co-create solutions that satisfy both parties' core constraints.

---

### 2. Communicating Organizational Change (ADKAR)
- **Awareness:** Why the change is happening now.
- **Desire:** What improves for the team.
- **Knowledge & Ability:** Training and time to adapt.
- **Reinforcement:** Celebrating early wins."""
                }
            ],
            "quizzes": [
                {
                    "title": "Psychological Safety Quiz",
                    "question": "Which manager behavior most directly strengthens psychological safety within a team?",
                    "option_a": "Demanding zero mistakes during public reviews",
                    "option_b": "Replacing blame with curiosity about process gaps when errors occur",
                    "option_c": "Answering every question on behalf of junior staff",
                    "option_d": "Canceling retrospectives when projects run smoothly",
                    "correct_option": "B",
                    "explanation": "Focusing on process learning rather than personal blame encourages transparency, faster problem detection, and continuous improvement."
                },
                {
                    "title": "Effective Delegation Quiz",
                    "question": "What is the best practice when delegating a major initiative to a capable team member?",
                    "option_a": "Dictate every step-by-step action they must take",
                    "option_b": "Define clear outcomes, constraints, and check-in milestones while giving them autonomy on execution",
                    "option_c": "Hand off the task with no context or deadline",
                    "option_d": "Take the task back at the first minor question",
                    "correct_option": "B",
                    "explanation": "Delegating clear outcomes and guardrails empowers ownership and develops leadership capability across the team."
                }
            ]
        },

        # 7. Time Management & Productivity (Free)
        {
            "title": "Time Management, Deep Work & Personal Productivity Systems",
            "category": "Productivity",
            "course_type": "non_technical",
            "level": "Beginner",
            "price": 0.0,
            "instructor_email": "sarah.jenkins@learnhub.com",
            "description": "Reclaim focus from constant notifications. Build sustainable prioritization habits using the Eisenhower Matrix, time-blocking, energy management, and weekly reviews.",
            "lessons": [
                {
                    "title": "1. Prioritization Mastery: Eisenhower Matrix & Impact vs. Effort",
                    "video_url": "",
                    "content": """# Prioritization Mastery: Eisenhower Matrix

Being busy is not the same as making meaningful progress. Distinguish **urgent** noise from **important** long-term leverage.

---

### 1. The Four Quadrants
1. **Urgent & Important (Do Now):** Critical deadlines, active customer issues.
2. **Not Urgent & Important (Schedule):** Strategic planning, skill building, relationship nurturing, preventive systems—*this is where career growth happens*.
3. **Urgent & Not Important (Delegate / Batch):** Routine interruptions and unscheduled pings.
4. **Neither Urgent Nor Important (Eliminate):** Mindless scrolling and low-value busywork.

---

### 2. The Rule of Three
Pick **at most 3 Most Important Tasks (MITs)** every morning before opening email or chat."""
                },
                {
                    "title": "2. Time-Blocking & Deep Work Protocols",
                    "video_url": "",
                    "content": """# Time-Blocking & Deep Work Protocols

Every context switch leaves **attention residue**, costing 15–25 minutes to regain deep concentration.

---

### 1. Designing Your Ideal Week
- **Deep Work Blocks (90 mins):** Protected calendar blocks during your peak biological energy hours with notifications silenced.
- **Batch Processing Windows:** Handle email, Slack/Teams messages, and quick admin tasks in two dedicated 30-minute windows (e.g., 11:30 AM and 4:00 PM).
- **Buffer Zones:** Leave 20% unscheduled margin for unexpected priorities."""
                },
                {
                    "title": "3. The Weekly Review & Sustainable Habit Loops",
                    "video_url": "",
                    "content": """# The Weekly Review & Sustainable Habit Loops

A 25-minute Friday review keeps your commitments trusted and your mind calm over the weekend.

---

### 1. Five-Step Friday Reset
1. Clear inboxes and capture lingering loose tasks into one trusted list.
2. Review wins from the past week to reinforce momentum.
3. Audit next week's calendar and protect focus blocks early.
4. Defer or drop low-impact commitments proactively.
5. Select your top 3 outcomes for Monday morning."""
                }
            ],
            "quizzes": [
                {
                    "title": "Eisenhower Matrix Quadrant Quiz",
                    "question": "In the Eisenhower Matrix, where do high-leverage activities like strategic planning, learning, and preventive health belong?",
                    "option_a": "Quadrant 1: Urgent & Important",
                    "option_b": "Quadrant 2: Important, Not Urgent",
                    "option_c": "Quadrant 3: Urgent, Not Important",
                    "option_d": "Quadrant 4: Neither Urgent nor Important",
                    "correct_option": "B",
                    "explanation": "Quadrant 2 (Important, Not Urgent) drives long-term growth and reduces future emergencies when scheduled intentionally."
                },
                {
                    "title": "Context Switching & Deep Work Quiz",
                    "question": "Why is batching email and chat checks into dedicated windows effective for knowledge workers?",
                    "option_a": "It reduces attention residue from constant context switching during deep focus work",
                    "option_b": "It guarantees you never receive any emails",
                    "option_c": "It doubles the length of every meeting",
                    "option_d": "It removes the need to prioritize tasks",
                    "correct_option": "A",
                    "explanation": "Checking messages continuously fragments focus; batching communication preserves long uninterrupted blocks for high-value thinking."
                }
            ]
        },

        # 8. Product Management & Go-To-Market Strategy (Paid)
        {
            "title": "Product Management & Go-To-Market Strategy",
            "category": "Product Management",
            "course_type": "non_technical",
            "level": "Advanced",
            "price": 59.99,
            "instructor_email": "alex.rivera@learnhub.com",
            "description": "Lead product strategy from market discovery and North Star metrics to RICE roadmap prioritization, PRD authoring, pricing strategy, and cross-functional launch execution.",
            "lessons": [
                {
                    "title": "1. Product Discovery, PRDs & North Star Metrics",
                    "video_url": "",
                    "content": """# Product Discovery, PRDs & North Star Metrics

Great product managers obsess over **outcomes delivered to users**, not just shipping a long list of features.

---

### 1. Choosing a North Star Metric (NSM)
A strong North Star Metric captures the core value users receive and correlates with long-term business growth:
- **Learning Platform:** *Weekly Active Learners Completing Lessons*.
- **Collaboration App:** *Weekly Teams Sending 50+ Messages*.

---

### 2. Lean Product Requirements Document (PRD)
- **Problem & Evidence:** User quotes, support ticket trends, funnel drop-off data.
- **Target Audience & Non-Goals:** Explicitly list what this release will NOT solve.
- **Success Criteria:** Target KPI lift 30 days post-launch."""
                },
                {
                    "title": "2. Roadmap Prioritization with RICE & Kano Models",
                    "video_url": "",
                    "content": """# Roadmap Prioritization with RICE & Kano Models

Objectivity beats the loudest voice in the room when ranking competing initiatives.

---

### 1. The RICE Scoring Formula
`RICE Score = (Reach * Impact * Confidence) / Effort`
- **Reach:** Users affected per quarter (e.g., `2,000` learners).
- **Impact:** `3` (Massive), `2` (High), `1` (Medium), `0.5` (Low).
- **Confidence:** `100%` (High data), `80%` (Medium), `50%` (Low).
- **Effort:** Person-months required across design, engineering, and ops.

---

### 2. Balancing Kano Categories
- **Must-Haves:** Baseline reliability and security expected by default.
- **Performance Differentiators:** Faster workflows, clearer pricing, better reporting.
- **Delighters:** Unexpected moments that spark organic referrals."""
                },
                {
                    "title": "3. Go-To-Market (GTM) Launch Playbook & Pricing Tiers",
                    "video_url": "",
                    "content": """# Go-To-Market (GTM) Launch Playbook

Shipping code or finalizing a service is only half the launch—adoption requires coordinated Go-To-Market readiness.

---

### 1. Cross-Functional Launch Checklist
- **Positioning & Messaging:** Clear one-line benefit + customer FAQ.
- **Enablement:** Train support, sales, and customer success teams 1 week pre-launch.
- **Rollout Strategy:** Beta cohort -> 25% staged rollout -> 100% general availability.
- **Post-Launch Review (Day 14 & Day 30):** Compare actual activation & retention against PRD goals."""
                }
            ],
            "quizzes": [
                {
                    "title": "RICE Prioritization Formula Quiz",
                    "question": "In the RICE prioritization framework, which factor sits in the denominator and reduces the overall score as it grows?",
                    "option_a": "Reach",
                    "option_b": "Impact",
                    "option_c": "Confidence",
                    "option_d": "Effort",
                    "correct_option": "D",
                    "explanation": "RICE divides (Reach x Impact x Confidence) by Effort, prioritizing initiatives that deliver maximum user value per unit of team effort."
                },
                {
                    "title": "North Star Metric Purpose Quiz",
                    "question": "What makes a North Star Metric effective for guiding cross-functional product teams?",
                    "option_a": "It measures raw pageviews regardless of user success",
                    "option_b": "It reflects real value delivered to customers while predicting sustainable business growth",
                    "option_c": "It changes every single week",
                    "option_d": "It tracks only internal meeting count",
                    "correct_option": "B",
                    "explanation": "A North Star Metric aligns product, marketing, and customer success around sustained user value rather than short-term vanity numbers."
                }
            ]
        }
    ]
