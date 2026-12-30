/** What Rybot says in person. Every line here and in radio.txt has a recording, matched by its text (see src/audio/voice.ts). */
import type { Dict } from '../core/types';
export const SAY: Dict<string[]> = {
  arrive: ['Oh my gosh. Oh my gosh. You guys. You GUYS.', "Okay. Hi. Come here. Is that everybody? That's everybody. Okay.", "I've got soup. I've got a couch. Watch the step. Shoes."],
  arriveLost: ["Okay. Hi. Come here. I made a bed for everybody. I'm going to leave the other ones made, okay?"],
  followed: ['So, funny story. I think they followed you.'],
  busy: ["Can't talk, something's in the microwave."],
  quiet: ["I counted the miles again. I'll leave the porch light on."],
  night: ['Okay. Here they come. Everybody stay off the lawn. Except for the fighting.', "Sun's down. I turned the porch light up so you can see them. They can see you too. Sorry.", 'Everybody good? Everybody got a thing? Okay. Thing time.', "I brought sodas. They're for throwing."],
  boss: ["That one's big. That one's really big. I'm fine.", "I know that one. We don't like each other."],
  hurt: ["That's my HOUSE. People LIVE here.", 'Not the window. I just did that window.'],
  down: ["Somebody's down! I'm coming. I'm slow, but I'm coming!"],
  reboot: ["I'm good. I'm good."],
  won: ["Is it over? It's over. Who wants soup?", "We did it. Nobody touch anything. I'm going to get a broom.", "Good morning! It's morning! We HAVE a morning!", "That's another one. I put a sticker on the calendar."],
  lost: ["It's okay. It's okay. It's just stuff. Is everybody downstairs?"],
  emp: ["Cover your electronics. Not me. I'm the electronics."],
  strike: ["Okay, don't look up. Or do. It's pretty."],
  upgrade: ['Ooh. That tickles. Is it supposed to tickle?', 'How do I look? Be honest. Be a little honest.', 'I feel taller. Am I taller?'],
  poke: ["Hey. What's up. Nothing? That's okay.", "I'm just standing here. I like standing here.", "You want to see the tapes? No pressure. They're alphabetized.", "Do you think the lawn's mad at me?", 'Shoes. I saw that.'],
};
