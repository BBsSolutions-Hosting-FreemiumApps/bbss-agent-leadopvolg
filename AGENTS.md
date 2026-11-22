# AGENTS.md — bbss-agent-leadopvolg

## Project
Managed agent (Mistral Agents SDK 1.1.3) die leads uit de veiligheidscheck van
bbss.pro opvolgt met precies één opvolgmail via Resend. Versturen gebeurt alleen
na expliciete goedkeuring van Ben (permission rule decision="ask" op
verstuur_opvolgmail).

## Vaste regels voor elke AI-assistent op deze repository
1. Audit eerst: bij elke wijzigingsopdracht eerst een ronde die alleen
   rapporteert. Fixes pas na expliciete goedkeuring van Ben.
2. Nooit twee AI-tools tegelijk op dezelfde repository.
3. Antwoorden in het Nederlands; code, identifiers en termen mogen Engels zijn.
4. Geen nieuwe dependencies zonder overleg met Ben.
5. Secrets (RESEND_API_KEY) staan in de Mistral Studio Secret Manager en komen
   nooit in deze repository.
6. De gedragsregels in `main.py` (INSTRUCTIES) zijn leidend voor het gedrag van
   de agent; wijzig ze alleen na instructie van Ben.
