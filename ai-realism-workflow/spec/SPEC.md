# ai-realism-workflow

Asset-first AI ad workflow: approved character/location/prop sheets -> timed scene prompts with blocking -> several takes -> edit (Soul Cinema, Seedream, Seedance).

## Goal

Produce a realistic multi-shot AI commercial whose shots read as one film, with consistent characters, locations and props.

## Steps

1. Build reusable assets first, one project with handles (@char_x, @loc_y, @prop_z): character sheet on grey (identity portrait + outfit front/back neck-down), locations built around the action (one seat per person, clear camera path, 3/4 depth), recurring props designed separately.
2. Fix near-misses with an image-edit model (preserve face/glasses/clothes) instead of regenerating; save corrected versions under new handles.
3. Get the asset sheets approved before writing scenes.
4. Write timed scene prompts: style header first (lens, colour, light, pace) then shot windows; duration, action, dialogue, transition; final timestamp = requested duration.
5. Blocking: establish wide, anchor each person to a landmark; draw a top-down diagram for overheads; a new angle is not permission to swap people.
6. Transitions: match subject size/position/pose and continue the camera move across the cut; land cuts on a clear action; follow the hero prop.
7. Packshot: product reads first, one focus change to the payoff, brand line immediately.
8. Generate 2-4 takes per scene with all asset images attached; assemble selected moments.

## Edge cases

- Text-only prompts will not reproduce a face/take; always attach the asset images.
- The duration field in the tool keeps the previous value: re-check it.
- No background score in generated scenes (diegetic performance excepted).

## Don'ts

- Don't clone a real person's face or voice.
- Don't regenerate a nearly-right asset: edit it.

## Keys

Env NAMES only (values live in the lp vault; run through `lp run`): VAST_API_KEY, HIGGSFIELD_API_KEY
