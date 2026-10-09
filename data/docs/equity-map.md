# Haitian Educational Equity Map

**Problem:** Haitian communities' educational needs are invisible in most planning tools — there's no easy way to
see where language barriers, low internet access, and school support gaps overlap.

**What was built:** a geospatial platform overlaying Haitian population density, a composite educational-need
score, and school/library locations across the NYC and Miami metros, with server-side caching cutting page load
by 85%+. It includes a grounded LLM Q&A feature: the model only selects a query tool, tested code computes every
figure, and the server verifies each ZIP code and citation before it reaches the user — scoring 120/120 on a
40-question golden set across 3 runs and 36/36 on held-out rewordings, at roughly $0.001 and 4 seconds per query.
The project is used in consulting conversations with nonprofits in Little Haiti and Pompano Beach/Margate.

**Learned:** the same on-the-ground research into Haitian Creole speakers that shaped Polyflow surfaces directly
in where the educational need is greatest — and grounding an LLM's output in verified, server-side computation
(rather than trusting its arithmetic) is what makes a Q&A feature trustworthy enough to show a nonprofit partner.

**Stack:** Next.js, TypeScript, Plotly.js, Claude API, US Census ACS, GeoJSON.
