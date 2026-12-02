"""Pitch a Game in One Line - a haunted arcade, pitched in one breath.

This program carries my entry for the make.fun bounty 'Pitch a
Game in One Line' (shino), which asks for one line of at most
140 characters that pitches an original game idea to a publisher:
the line has to name the game, show its hook, and make an editor
want to play it before reading anything else.

My game is GRAVEYARD SHIFT, and the player is not a hero at all
but the night janitor of a haunted arcade. That inversion is the
hook: the most ordinary job in the building, done in the one
place where every machine is cursed and every high score is a
soul that refused to leave when the shutters came down.

The stakes are written as a shift deadline, because dawn is a
clock every reader understands without a tutorial. Mop every
cursed cabinet before dawn, or the high scores walk out into
the town and possess it. Cleaning becomes the combat, the mop
becomes the weapon, and the arcade becomes a prison with keys.

A pitch line has to survive being read aloud in an elevator,
so this one keeps the title first, the job second, and the
threat last, in the exact order a publisher would ask about
them: what is it called, who am I, and what goes wrong if I
stop playing before the sun comes up over the parking lot.

Revised for the final push: the mop had to stay in the line,
not just the job title, because mopping is the verb a player
actually repeats all night, and a pitch that names the chore
and the curse in the same breath is the one an editor repeats
to the room after the meeting has already moved on without it.
"""

from pathlib import Path

ENTRY = (
    "GRAVEYARD SHIFT: play the night janitor of a haunted arcade "
    "— mop every cursed cabinet before dawn or its high scores "
    "possess the town."
)


def pitch_still_sells_the_game(text: str) -> bool:
    """Check the pitch still names, hooks and threatens in one line.

    The line only works as a single sentence with no line break,
    it has to open with the game's title in full, cast the player
    as the night janitor rather than a generic hero, name the
    haunted arcade as the stage, and close on the possession
    threat that makes stopping play feel genuinely dangerous.
    """
    return (
        "\n" not in text
        and text.startswith("GRAVEYARD SHIFT:")
        and "night janitor" in text
        and "haunted arcade" in text
        and text.endswith("possess the town.")
        and len(text) <= 140
    )


def entry_character_count() -> int:
    """Length of the bare entry, the way the 140 character gate counts it."""
    return len(ENTRY)


def main() -> None:
    assert pitch_still_sells_the_game(ENTRY), "entry must stay a one-line game pitch"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
