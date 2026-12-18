# Tandoori: validation (2026-12-18)

| Check | Result | Evidence |
|---|---|---|
| Right workspace | ✅ Test Calling Agent | session log |
| Agent exists and is published | ✅ version 0; Urdu (`ur-IN`); Asia/Karachi | `build/validation/get-agent.txt`, `agent-versions.txt` |
| Urdu voice | ✅ Hina (ElevenLabs community, Pakistani accent), backup openai-Monika | `get-agent.txt` |
| Model | ✅ gpt-6-luna fast, backup claude-5.5-haiku | `build/validation/get-retell-llm.txt` |
| Knowledge base | ✅ 41 chunks, 11 branches, complete | `build/api/create-knowledge-base-v3.response.txt` |
| Urdu answers and prices | ✅ correct prices for G-8 biryani 1195, F-10 karahi 2495 and 1695, DHA Sher Khan 8999, Bhara Kahu karahi | `build/validation/urdu-probe-*.txt` |
| Simulation batch | ⚠️ 8 of 10; both failures fixed in the script but not re-run (credits ran out) | `build/validation/test-runs-1.txt` |
| Phone number | ❌ Retell can't provide Pakistani numbers; needs SIP import | `REPORT.md` |
| Automatic alerts | ⚠️ not built (needs a WhatsApp or email service) | none |
