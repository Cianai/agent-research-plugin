# Custom Agent Deployment Guide

> How to deploy the 4 pre-configured Notion Custom Agents for your research workspace.

## Prerequisites

- Notion workspace with the 4-database research hub set up
- Notion Business or Enterprise plan (Custom Agents require Business+)

## Deployment Steps

### 1. Research Q&A Agent

1. Go to Settings -> Agents -> Create Agent
2. Name: **Research Q&A**
3. Trigger: **@mention** (available in any page)
4. Paste instructions from [`agents/research-qa.md`](../agents/research-qa.md)
5. Grant access: Research Papers DB (read), Research Findings DB (read), Reading Lists DB (read)
6. Test: @mention the agent in any page and ask "What papers do we have on peer support?"

### 2. Essay Progress Reporter

1. Create Agent -> Name: **Essay Progress Reporter**
2. Trigger: **Schedule** — Monday 9:00am
3. Paste instructions from [`agents/progress-reporter.md`](../agents/progress-reporter.md)
4. Grant access: Essay Projects DB (read), Reading Lists DB (read)
5. Test: Run manually and check that a progress snapshot page is created

### 3. Paper Intake Router

1. Create Agent -> Name: **Paper Intake Router**
2. Trigger: **Database event** — page added to Research Papers DB
3. Paste instructions from [`agents/paper-intake.md`](../agents/paper-intake.md)
4. Grant access: Research Papers DB (read), Reading Lists DB (write), Essay Projects DB (read)
5. Test: Add a test paper with Domain Tags matching an active essay's themes

### 4. Workspace Setup Guide

1. Create Agent -> Name: **Workspace Setup Guide**
2. Trigger: **@mention**
3. Paste instructions from [`agents/setup-assistant.md`](../agents/setup-assistant.md)
4. Grant access: All 4 databases (read)
5. Test: @mention and ask "Help me set up views for Research Papers"

## Best Practices

These agents follow Notion's official Custom Agent guidelines:

- **One agent, one job** — each agent has a single, clear purpose
- **Outcome-focused** — instructions start with what success looks like
- **Scoped access** — each agent only accesses the databases it needs
- **Edge cases defined** — every agent specifies what to do when data is missing
- **"Done" is explicit** — each agent defines its completion criteria
- **Parallel tool use** — agents read independent databases simultaneously

## Customization

To adapt these agents for your own research workspace:

1. Replace database names with your own database names
2. Update the domain tag matching in Paper Intake Router to match your academic disciplines
3. Adjust the Essay Progress Reporter schedule to your preferred day/time
4. Add additional edge cases specific to your workflow

## Note on Template Distribution

Custom Agents cannot be included in Notion Marketplace templates (they are workspace-scoped). The agent instruction pages above are designed to be copied and pasted into your own Custom Agent configuration. This is the standard approach used by all Notion agent templates.
