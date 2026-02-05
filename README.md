# Package Sorting Function

This repository contains a solution for sorting packages in Smarter Technology’s robotic automation factory.  
The function determines the correct stack for each package based on its dimensions and mass.

## Objective

The objective is to classify packages into the appropriate stack according to predefined volume and weight rules.

## Rules

A package is considered **bulky** if:
- Its volume (width × height × length) is greater than or equal to 1,000,000 cm³, or
- Any one of its dimensions is greater than or equal to 150 cm

A package is considered **heavy** if:
- Its mass is greater than or equal to 20 kg

## Stack Classification

- **STANDARD**  
  Packages that are neither bulky nor heavy.

- **SPECIAL**  
  Packages that are either bulky or heavy, but not both.

- **REJECTED**  
  Packages that are both bulky and heavy.

## Function Signature

The function accepts the following parameters:
- width (cm)
- height (cm)
- length (cm)
- mass (kg)

The function returns one of the following strings:
- `STANDARD`
- `SPECIAL`
- `REJECTED`

## Usage

Call the function by passing the package dimensions and mass to receive the appropriate stack classification.

## Evaluation Criteria

- Correct implementation of sorting logic  
- Clean and readable code  
- Proper handling of edge cases  

## Time Constraint

This solution follows the challenge guideline of completing the task within 30 minutes.
