#!/usr/bin/env python3
"""Write a dog's one-line Yelp review of living with its person.

Why the line works, beat by beat:
- "★★★★☆" leads with the rating, Yelp-style, before any explanation:
  clearly a review, clearly not quite five stars.
- "Service is one man in pajama pants" frames the owner as the entire
  staff of a very small establishment, seen from the floor up.
- The complaints are dog-specific, not stock kibble grumbling: he
  "locks the good trash" (only a dog ranks trash) and calls 6 a.m.
  "too early" (only a dog thinks dawn is a reasonable opening hour).
- The turn — he "warms my blanket in the dryer on rainy nights like a
  spa towel" — is one exact household detail that could only belong to
  this dog and this person, and it is the thing it keeps coming back for.
- "I renew my lease daily" closes the review by converting loyalty into
  tenancy: the dog is not a pet, it is a satisfied long-term resident.
"""

import os

LINE = (
    "★★★★☆ Service is one man in pajama pants who locks the good trash, "
    "calls 6 a.m. 'too early,' then warms my blanket in the dryer on "
    "rainy nights like a spa towel. I renew my lease daily."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
