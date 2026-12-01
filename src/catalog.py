"""Survey fields and sponsor questions. No interface dependencies."""

YEAR = 2026
PRO_CODER = "I create code as a primary part of my job"
IT_SERVICES = "IT services, consulting, systems integration, or managed services"
CODING_AI = "AI coding assistants or coding agents"
AXES = {
    "1 · Adoption": {
        "question": "Which developer groups are ready for a pilot?",
        "decision": "Recruit a pilot across experience levels and roles; use adoption differences to plan support.",
        "fields": {"AISelect": "AI tools used at work", "AIFreq_1": "Coding assistant frequency", "AISentiment": "Attitude toward AI", "AIUse": "AI use in the organization", "AIAvoid": "Reasons for avoiding AI"},
    },
    "2 · Tools & procurement": {
        "question": "Which assistants and selection criteria should enter the shortlist?",
        "decision": "Use reported familiarity to inform a shortlist. Validate quality, cost and client constraints in a company pilot; popularity is not a quality ranking.",
        "fields": {"AICodeAgentHaveWorkedWith": "Coding assistants used in the past year", "AICodeAgentWantToUseNext6Months": "Coding assistants wanted in the next 6 months", "AIAdopt": "Adoption criteria", "AICost": "Cost and usage-limit effects", "AIToken": "Organization spending controls"},
    },
    "3 · Tasks & perceived value": {
        "question": "Which development tasks are candidates for the pilot?",
        "decision": "Choose bounded tasks and measure review time, defects and completion time internally. Reported usefulness is not measured productivity or ROI.",
        "fields": {"AIWorkCurrentlyUse": "Tasks currently supported by AI", "AIWorkExpectMore": "Tasks expected to use more AI", "AIImpact_2": "Perceived usefulness: implementation", "AIImpact_4": "Perceived usefulness: debugging/refactoring", "AIImpact_5": "Perceived usefulness: documentation", "AIComplex": "Handling of complex tasks"},
    },
    "4 · Trust & verification": {
        "question": "What review practices should accompany access to an assistant?",
        "decision": "Pair access with tests, code review and source verification. Treat survey responses as evidence about practices, not a security audit.",
        "fields": {"AITrust": "Trust in AI output", "AIWorkNext": "Checks before using AI-generated answers", "KnowledgeSourceAI": "Importance of source attribution", "AIRetain": "Control of AI memory", "KnowAgentTrust": "Control over work information"},
    },
    "5 · Learning & enablement": {
        "question": "What support will developers need during rollout?",
        "decision": "Combine hands-on workshops with reusable internal examples and mentoring. Learning activity does not establish competence or a training deficit.",
        "fields": {"LearnAI": "Where respondents learned AI", "LearnAIHow": "AI learning channels", "ContextProblems": "Barriers to obtaining work context", "ContextWork": "Ways of preparing context", "AITry": "Organization approach to AI"},
    },
}
FILTER_COLUMNS = ["ResponseId", "Country", "CodeMain", "Role", "Industry", "OrgSize", "WorkExp", "Employment"]
FIELDS = list(dict.fromkeys(FILTER_COLUMNS + [f for axis in AXES.values() for f in axis["fields"]]))
