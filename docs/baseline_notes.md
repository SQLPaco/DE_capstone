# Week 0 Baseline Notes

## 1. What Was Completed

### Python baseline

- Read the supplied JSON transaction file.
- Iterated through the transaction records.
- Converted valid amount values from text to numeric values.
- Standardized valid transaction types to uppercase.
- Rejected transaction `1003` because its amount was `"invalid"`.
- Continued processing after the rejected record.
- Wrote transactions `1001`, `1002`, and `1004` to `data/sample/baseline_transactions_clean.csv` with the required columns.

### SQL baseline

- Joined the `members`, `accounts`, and `transactions` tables.
- Used a CTE to aggregate at the member grain.
- Calculated transaction count and signed transaction total for each member.
- Used `RANK()` to rank members by total transaction amount from highest to lowest.
- Saved the completed Oracle SQL query as `sql/baseline_query.sql`.

### Completion level

Both baseline deliverables were completed **with guidance**. The final behavior is correct, but substantial debugging hints and conceptual explanations were used. This is useful diagnostic evidence and should not be recorded as independent completion.

## 2. What Was Understood

The following understanding was demonstrated during the work:

- Parsed JSON becomes ordinary Python data structures: a list containing transaction dictionaries.
- Dictionary values are accessed through keys such as `transaction["amount"]`.
- A converted or uppercased value must be assigned if the changed value needs to be retained.
- Valid records must be appended inside the valid branch so rejected records do not reach the output CSV.
- A CSV written from dictionaries requires field names that exactly match the dictionary keys.
- SQL must first aggregate multiple transaction rows into one row per member before ranking member totals.
- Removing `PARTITION BY member_id` is necessary when all members must be ranked against one another.
- SQL dialect matters. The final query was reviewed as Oracle SQL used in a PL/SQL environment rather than as SQLite.

## 3. Documentation and Guidance Used

- Python traceback messages were used to identify path, type, dictionary-access, conversion, and CSV-writing errors.
- Guidance was used for `pathlib.Path`, `json.load`, dictionary assignment, list `append`, and `csv.DictWriter`.
- Guidance was used for CTE grain, Oracle string literals, Oracle `GROUP BY` rules, and ranking-window behavior.
- The Week 0 challenge instructions and supplied logical table data were used as the acceptance criteria.
- No specific official documentation pages consulted by the learner were recorded during the assessment.

## 4. What Was Confusing or Required Guidance

### Python

- The difference between a file path, an open file, JSON text, and parsed Python data.
- Expanding `~` in a `Path`.
- Accessing dictionaries by key rather than by numeric position.
- Saving the result returned by `float()` and `upper()`.
- Understanding indentation and which branch executes `append()`.
- Understanding that `list.append()` modifies the list and returns `None`.
- Matching `DictWriter` field names to dictionary keys exactly.
- Separating the output file path from file creation and movement.

### SQL

- Separating aggregation from ranking.
- Understanding that `PARTITION BY member_id` creates one ranking partition per member.
- Grouping only by nonaggregated member fields.
- Distinguishing Oracle SQL rules from the behavior of another SQL engine.

## 5. Errors Encountered

### Python

- Passed a `Path` object to `json.loads()` instead of reading JSON from the file.
- Used `~` without expanding the user directory.
- Pointed the JSON loader at the Python script instead of the JSON input.
- Accessed transaction dictionaries with numeric indexes, causing `KeyError`.
- Attempted to convert the literal `"invalid"` to `float`, causing `ValueError`.
- Called a list as though it were a function.
- Appended rejected records because `append()` was outside the valid branch.
- Appended only rejected records when `append()` was moved into the wrong branch.
- Used misspelled CSV field names, causing `DictWriter` to reject the dictionaries.
- Initially used the wrong output filename.

### SQL

- Omitted a comma between selected expressions.
- Used column names that did not match the supplied schema.
- Initially ranked transaction-level data instead of aggregated member totals.
- Joined an obsolete CTE back to detail rows.
- Placed a semicolon inside the CTE.
- Partitioned the ranking by member, which would give each member rank `1`.
- Put aliases and aggregate functions inside `GROUP BY`.
- Initially saved the revised query under the wrong filename.

## 6. What Could Not Be Completed Independently

- The Python baseline was not completed independently. File handling, parsed JSON structure, dictionary mutation, branching, list accumulation, and CSV output required repeated targeted guidance.
- The SQL baseline began from a stronger foundation, but the CTE grain, window partition, Oracle grouping rules, and final query structure required guidance.
- The Oracle query was evaluated logically against the supplied data; it was not executed against a local Oracle database during this review.

## 7. Coach Assessment

### Overall verdict

**Week 0 Python baseline: Complete with guidance**  
**Week 0 SQL baseline: Complete with guidance**

### What was done well

- Persisted through repeated errors instead of abandoning the assessment.
- Asked focused questions about errors and applied corrections incrementally.
- Improved the code without having the complete solution written on the learner's behalf.
- Correctly explained why valid records must be appended inside the valid branch.
- Correctly explained why member totals must be calculated before ranking.
- Caught and corrected the evaluator's incorrect SQLite assumption by specifying Oracle SQL/PL/SQL as the intended environment.
- Produced correct final Python output and a logically correct final Oracle SQL query.

### Current comprehension

Python comprehension is at an early foundational level. The learner can follow targeted guidance and explain some corrected behavior afterward, but does not yet consistently predict how data types, return values, mutation, indentation, and exceptions affect program flow. The final script demonstrates learning during the exercise, but it should not yet be treated as evidence that the same pipeline could be rebuilt independently.

SQL comprehension is stronger. The learner showed familiarity with joins, aggregation, CTEs, and window functions, but needed help managing row grain and understanding exactly when grouping and ranking occur. The final query shows a workable foundation, while partitioning and Oracle grouping semantics need more practice.

### Main strengths

- Persistence and willingness to debug
- Existing familiarity with relational joins and aggregation
- Ability to absorb a focused explanation and apply it
- Willingness to question an incorrect technical assumption
- Honest communication about unfamiliar material

### Main gaps

- Python lists, dictionaries, assignment, return values, and control flow
- File-path and file-object handling
- General exception handling instead of checking for one hard-coded invalid value
- Writing small, direct, repeatable file-processing code
- SQL grain analysis before writing aggregates or window functions
- Window `PARTITION BY` semantics
- Oracle-specific grouping and string-literal syntax

### Recommended course emphasis

Week 1 should emphasize Python data structures, functions, file handling, exceptions, and separating extraction, transformation, and loading into understandable steps. The learner should reproduce a small JSON-to-CSV transformation without copying the baseline script.

SQL practice should continue with short exercises that require the learner to state the intended row grain before writing the query, then explain whether each window function operates across the whole result or within partitions.

## 8. Optional Improvements to the Baseline Work

- Replace the hard-coded `amount != "invalid"` check with conversion-based exception handling.
- Use singular variable names for one transaction record.
- Define the CSV destination directly rather than creating and moving a file.
- Correct spelling in messages and comments.
- Count `transaction_id` in the SQL query to express transaction count more directly.
- Add a final `ORDER BY amount_rank` if deterministic display order is desired.
