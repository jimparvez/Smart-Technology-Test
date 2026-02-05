Package Sorting Function

This project implements a package sorting function for Smarter Technology’s robotic automation factory. The function determines how packages should be dispatched based on their dimensions and mass.

Objective

The goal is to classify packages into the correct stack according to predefined rules related to volume, dimensions, and weight.

Sorting Rules

A package is considered bulky if:

Its volume (width × height × length) is greater than or equal to 1,000,000 cm³

OR any one of its dimensions is greater than or equal to 150 cm

A package is considered heavy if:

Its mass is greater than or equal to 20 kg

Stack Classification

STANDARD
Packages that are neither bulky nor heavy.

SPECIAL
Packages that are either bulky or heavy (but not both).

REJECTED
Packages that are both bulky and heavy.

Function Description

The function accepts four parameters:

width (cm)

height (cm)

length (cm)

mass (kg)

It returns a string indicating the stack where the package should be dispatched:

"STANDARD"

"SPECIAL"

"REJECTED"

Example Usage

Call the function with the package dimensions and mass to receive the appropriate stack classification.

Evaluation Criteria

Correct implementation of sorting logic

Clean and readable code

Proper handling of edge cases

Time Constraint

This solution is designed to be completed within 30 minutes, as per the challenge guidelines.
