# ZANS horse + jockey blueprint workflow (detailed)

Approved examples: Jonbon (Alex's own PDF) and Ombudsman (approved 30 Nov 2026). Rules: be FAST, do exactly what Alex asks, never drop anything he asked for, study his photos completely.

## 1. Collect and study Alex's photos
1. Use only the photos Alex gives. They are for reading the horse, never shown in any output. No fetched or news photos.
2. Zoom into every photo. Write a leg-by-leg list before building anything:
   - Coat: colour name and hex (check several photos, sun changes colour), mane, forelock, tail, black points.
   - Face: forehead patch, stripe (width, how it widens), nose, muzzle, lips and chin, eye colour.
   - Near fore, off fore, near hind, off hind: white or dark, and how high (hoof, coronet, pastern, fetlock, cannon, knee).
   - Body marks, whorls, ermine marks or spots in the white.
   - Tack: browband, noseband, bridle, reins, breastplate, saddlecloth colour and number.
   - Build, size and gait.
3. Mark each item CONFIRMED, UNCERTAIN or NOT VISIBLE. Never guess. His photos beat anything else. Ask Alex for another photo if a detail matters.

## 2. Silks, caps and jockey
1. Silks colours and cap options from Alex's photos plus two independent sources (for example Racing Post and Sporting Life).
2. Make the sets Alex asks for (Ombudsman: blue cap and white cap).
3. Write the exact colour code (hex) for every element: body, sleeves, cap, seams, trim, breeches, boots, gloves.
4. Write a detailed pattern description for each set: what sits where on the body, sleeves and cap, any hoops, stars, sashes or trim, in words.
5. The jockey stays on every plate. Face hidden by pose only (head down, tucked low, goggles). No cheek, ear or mask showing.
6. If a jockey or trainer is named, check they are still active.

## 3. Copyright and rules check (before building)
Flag any risk to Alex first: protected silks (never Juddmonte), owner names, logos, brands. Never say "official". No AI wording in anything public. No owner names. Plain royal blue is allowed for Ombudsman because Alex said so.

## 4. Build the blueprint PDF (Jonbon layout, extended)
1. Page 1: summary and profile.
2. Markings leg by leg.
3. Exact colour code table for every element used.
4. Detailed silks pattern description for each set.
5. Master prompt anchor for each cap set.
6. Flat silks plate.
7. Horse from all sides: near side, off side, front, rear, three-quarter views and a bird's-eye (top-down) view, with every marking correct in every view.
8. Jockey on the horse in different riding positions: riding hard (driving finish), standing up in the stirrups, on the bridle (hands low, horse pulling), and a normal gallop, for each cap set.
9. A page listing anything unconfirmed, in plain words.

## 5. One quick check
1. Zoom-check legs, hooves, tail, proportions and framing; the horse must look real.
2. A fresh independent checker compares every plate against Alex's photos and the marking list: white legs and heights, stripe, face, tack colours, hex codes, silks pattern, face hidden, jockey present, right cap on the right set.
3. Fix failures once, re-check. No endless rounds.

## 6. Show Alex and ChatGPT
1. Post the PDF in the project chat as an attached file. Say what passed and what is unconfirmed.
2. Send it to ChatGPT through the #26 relay for PASS or REVISE.
3. If Alex is waiting, show it early and say plainly it is unchecked.

## 7. Lock the master
1. When Alex approves, save as "<Horse> blueprint APPROVED <date>.pdf". Never overwrite it.
2. Use it as the master for every image of that horse (recipe: press photograph style, two reference images, whole horse in frame, zoom check).
3. Save every correction from Alex to memory the same turn.

## LOCKED LEG MAP RULE (Alex 30 Nov 11:39, firm: must never happen again)
1. Before building ANY plate, write ONE locked leg map from Alex's photos: near fore, off fore, near hind, off hind (white or dark, and how high). Remember a horse facing LEFT in a photo shows its NEAR (left) side; facing RIGHT shows the OFF side.
2. The same leg map is applied to EVERY plate in the PDF: model sheets, all-sides sheet, bird's-eye, front, rear and every riding frame. In an off-side view the near fore is the far leg and the off fore is the camera-side leg.
3. Never leave a side as "not verified" in a way that lets a plate pass with a different leg. If the photos do not show a side, ask Alex or mirror the confirmed side and say so.
4. The checker must write down, for EVERY frame, which leg is white and tick it against the leg map. Any mismatch is redone before Alex sees the PDF.
5. Re-run this frame-by-frame check after every fix, because regenerating one frame can change the others.


## Step added 30 Nov: one locked leg map applied to every plate, checked frame by frame (see the horse-and-jockey workflow file).
Also: exact colour table, written silks pattern, jockey on the horse in several positions with face hidden, horse from all sides incl. bird's-eye.


## LESSONS ADDED 30 Nov (Alex, firm) - apply to every horse
1. Describe a leg by where it sits in the picture, then add near/off: "the foreleg closest to the camera is white, and the far foreleg, partly hidden behind it, is fully dark." Lead with camera-side wording per view.
2. Pose the white (camera-side) foreleg stepped FORWARD so the two forelegs separate and the white one is hard to swap. (Horses with no white: step a foreleg forward so any stray sock is easy to see.)
3. Always keep the prompt line that only ONE foreleg is white (or "no white on any leg"). Models still sometimes get it wrong, so always check every leg.
4. If the first result is wrong, EDIT it: pass the previous image back in and tell the model to change only the leg and keep everything else.
5. NEVER flip a wrong image horizontally: it fixes the side but the horse then faces right and breaks the facing-left rule.
6. Every blueprint ends with a BLUEPRINT CODE block (copy-paste, machine-readable, plus a one-line version and a per-frame check line); the final-check thread uses it as the tick list.

## REFERENCE ONLY RULE (Alex 30 Nov, firm)
The blueprint plates and reference pictures are for MODEL REFERENCE ONLY (identity: markings, colours, silks, tack). Never use a plate, crop or reference picture as the final picture in a post, video, listing or product. Every final image is NEW, with a different pose, angle and scene. Checker fails any final image that is a plate or near-copy of one.

## LEG MIX-UP PREVENTION (Alex 30 Nov, firm)
Every BLUEPRINT CODE has: a leg table by PICTURE position (front-left/front-right/back-left/back-right) per view with colour AND hoof; a leg diagram with a crossed-out wrong version; the hoof cue (white leg = pale hoof, dark leg = dark hoof); per-view status VERIFIED / NOT YET VERIFIED (only VERIFIED views may be used; start with side-on facing left); and a LEG_CHECK_LINE the checker fills in for every frame before ticking anything else.

## EVERY MARKING, NOT JUST LEGS (Alex 30 Nov, firm)
The per-view table, diagram, VERIFIED-views rule and check line cover EVERY marking and pattern: face stripe (thin to broad into the nose/muzzle), star, browband, noseband, breastplate, mane, tail, saddlecloth, hind-leg white, cap, silks pattern. For each view state where it sits in the picture (left/right, top/bottom) and what must NOT appear. Checker runs LEG_CHECK_LINE and MARKING_CHECK_LINE on every frame (BLUEPRINT CODE v1.4).
