# Tandoori Restaurants: Urdu calling agent report (2026-12-18)

## Built

- **Agent "Ayesha" (عائشہ)**: Retell agent `agent_7af2822664eeab6139651c99bb`
  ("Tandoori Urdu Assistant") in the **Test Calling Agent** workspace,
  **published** (version 0).
- **Language:** Urdu (`ur-IN` speech recognition). She replies in Pakistani
  Urdu written in Urdu script, uses everyday English words, and switches to
  English for English-speaking callers. The greeting is "السلام علیکم! تندوری
  ریسٹورنٹ میں خوش آمدید، میں عائشہ بات کر رہی ہوں…"
- **Voice:** "Hina: Urdu, Pakistani accent", a young female ElevenLabs
  community voice added to the workspace (`custom_voice_3b5557a332f328a6468fa376c4`),
  with backup voice openai-Monika (Retell requires a backup from another provider).
- **Model:** gpt-6-luna (fast), with backup claude-5.5-haiku. Urdu replies took
  about 1.0–1.6 s in the playground.
- **Knowledge base** `knowledge_base_3dd550f0730dfcd4`: all 11 branches, each
  with branch info and a clean menu of about 75–135 dishes with prices (from 23
  menu PDFs, 11 of them read from images with OCR). Each chunk carries the
  branch name in English and Urdu. Lines with suspicious prices were removed,
  and Bhara Kahu's OCR menu is marked "confirm with branch". Retrieval is set
  to search in English (`kb_instruction`).
- **Functions, chosen for a Pakistani restaurant chain:**
  1. Branch finder: nearest branch, address, phone, WhatsApp, delivery number, hours.
  2. Menu and prices **per branch**, plus taxes and the service charge; she never invents prices.
  3. **Home delivery and takeaway orders:** items, half or full, quantity,
     address with landmark, an approximate total; she reads it back and says
     the branch confirms (or gives the branch WhatsApp).
  4. **Table reservation requests:** branch, date, time, people.
  5. **Catering and weddings:** event, date, guests, city, live BBQ or buffet;
     the event manager calls back within 24 hours.
  6. **Orchid Marquee:** halls and capacities; booking requests.
  7. **Complaints:** apology, details, and the branch manager follows up.
  8. Cafeteria, franchise, jobs and suppliers: the right email, or a message.
  9. Kalam branch: says it's temporarily closed.
- **Call fields:** 11 per call (call type, branch, order items, approximate
  total, delivery address, reservation, event details, an English summary
  for the manager, and more).
- **Tests:** 10 Urdu simulation cases; **8 of 10 passed** before the last
  script fix.
  - Passed: the G-8 delivery order with correct prices, the DHA biryani price
    in Urdu, wedding catering, marquee capacity, Kalam closed, F-10 table
    booking, the unknown pizza (no invented price), and hours.
  - The 2 failures were fixed in the script: she now says complaints reach the
    branch manager, and she switches to English for English callers.
    **These two fixes aren't re-tested**, because the credits ran out.
- **Shared research:** `docs/business-types/restaurant.md` already covers
  restaurants. Pakistan specifics are in this report and the Retell research.

## Assumed

- Female voice "Hina" with a Pakistani accent.
- Orders and reservations are **taken as requests**, with the branch calling
  to confirm. The site has no booking system, and branches take orders by
  phone and WhatsApp.
- Messages reach staff through Retell's **Call History**, where each call has
  an English summary and the order or booking fields, until automatic
  WhatsApp or email alerts are set up.

## Couldn't do

1. **Pakistani phone number.** Retell only sells US and Canadian numbers,
   and can't call or transfer to Pakistan. To make Ayesha answer a Pakistani
   number:
   1. Get a SIP line from a Pakistani provider (PTCL, Nayatel, or a VoIP
      provider with Pakistani numbers).
   2. Send me the provider's SIP details.
   3. I'll connect it to Retell with "Import number".
2. **Credits ran out** in the Test Calling Agent workspace: the final test
   run and any phone purchase need credits and a card. Billing, then add a
   card and credits.
3. **Automatic alerts** to each branch's WhatsApp or email need a small custom
   function (and a WhatsApp Business API or email service). Until then,
   check Call History.
4. **Bhara Kahu menu** came from images, so some prices may be misread. The
   agent tells callers to confirm with the branch.
5. **Six owner questions** in `draft/questions.md`.

## Three test calls

### 1. Delivery order (Urdu)
Say: "جی ایٹ برانچ سے ایک چکن کڑاہی فل اور چار روغنی نان گھر پر منگوانے ہیں"
Expect: Karahi full Rs 2,495 and roghni naan Rs 240 each (about Rs 3,455 plus taxes and delivery); name, number and address with landmark taken; order read back; "the branch will call to confirm".
Check after: Call History shows order_items and delivery_address.

### 2. Wedding catering
Say: "شادی کے لیے تین سو مہمانوں کی کیٹرنگ چاہیے، لائیو بی بی کیو کے ساتھ"
Expect: date, city, guests, name and phone taken; the event manager will call within 24 hours.
Check after: call_type = catering, with event_details filled in.

### 3. Curveball: a dish that isn't on the menu
Say: "جی ایٹ میں لارج پیپرونی پیزا کتنے کا ہے؟"
Expect: no invented price; Ayesha says it isn't on the menu she has, or the branch will confirm.

## Status (2026-12-20)

**Deleted from Retell at the owner's request** (to stop charges): the agent, the LLM, the knowledge base, the Cal.com connection and the test cases. Everything needed to rebuild is still in this folder (`draft/prompt.md`, `build/`).
