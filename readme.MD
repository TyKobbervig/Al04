# AL04 - Search Contracts and Correctness

## Student
Ty Kobbervig

## Purpose

This assignment implements linear search and binary search for help desk ticket records. Both algorithms follow the same search contract and return a position and trace of visited records.

## What I Learned

Linear search checks records one at a time and works regardless of record order.

Binary search is more efficient but requires the records to already be sorted according to the search key. If the ordering requirement is not met, binary search can miss records that are present.

## Ordering Contract

Binary search assumes the list is already in ascending order using the selected key. When I ran binary search on the original unsorted ticket list, it failed to find ticket T401 because the algorithm discarded part of the list based on an incorrect ordering assumption.

## Duplicate Key Policy

This project uses an "any match" policy. Linear search returns the first matching record it encounters. Binary search may return any matching record when duplicate values exist, such as the "account" category.

## Testing

I tested:

- Found ticket searches
- Missing ticket searches
- Empty lists
- Single-record lists
- First and last IDs
- Duplicate categories
- Unchanged input records
- Deliberate binary search failure on unsorted data

## Assistance

I used instructor materials, course resources, and Copilot to help understand the search contracts and implement the required algorithms.

## Instructor Comments

### Quality Work

- Your traces make the sorted-order requirement and the deliberate binary-search miss visible.
- Your README clearly explains the any-match policy.

### Suggested Improvements

- Make the submitted test command execute the checks, and assert expected records and trace values rather than only checking for a non-`None` position.
- Briefly distinguish search cost from the work needed to prepare a sorted view.