# Black Box Testing Techniques

## 1. Introduction

Black Box Testing is a software testing technique in which the tester checks the functionality of an application without knowing its internal code or implementation.

The tester provides inputs and verifies whether the application produces the expected outputs.

The main objective is to validate application behavior against functional requirements.

## 2. Equivalence Partitioning (EP)

### Explanation

Equivalence Partitioning is a black-box testing technique that divides input data into groups called equivalence classes.

Values within the same group are expected to behave similarly. Instead of testing every possible value, we select representative values from each valid and invalid partition.

### Example: Age Validation

Assumption: An application accepts users aged 18 to 60.

- Invalid partition 1: Age below 18.
- Valid partition: Age between 18 and 60.
- Invalid partition 2: Age above 60.

Representative test cases:

- Input 15 – Expected: Rejected.
- Input 30 – Expected: Accepted.
- Input 65 – Expected: Rejected.

### Purpose

- Reduces the number of test cases.
- Avoids repetitive testing.
- Helps identify invalid and valid input conditions.

## 3. Boundary Value Analysis (BVA)

### Explanation

Boundary Value Analysis focuses on testing values at the edges of an input range.

Errors frequently occur at minimum and maximum limits. Therefore, testers check values at, just below, and just above these boundaries.

### Example: Password Length

Assumption: Password length must be between 8 and 20 characters.

Test cases:

- 7 characters – Expected: Rejected.
- 8 characters – Expected: Accepted.
- 9 characters – Expected: Accepted.
- 19 characters – Expected: Accepted.
- 20 characters – Expected: Accepted.
- 21 characters – Expected: Rejected.

### Purpose

- Identifies errors at input limits.
- Validates minimum and maximum constraints.
- Improves coverage around boundary conditions.

## 4. Decision Table Testing (DTT)

### Explanation

Decision Table Testing is used when application behavior depends on multiple conditions.

It organizes different combinations of conditions and their corresponding expected actions. This helps ensure that important combinations are tested.

### Example: Login Functionality

Consider these conditions:

- Condition 1: Username is valid.
- Condition 2: Password is valid.

Possible scenarios:

**Scenario 1:**
- Valid username.
- Valid password.
- Expected result: Login successful.

**Scenario 2:**
- Valid username.
- Invalid password.
- Expected result: Login failed with an error message.

**Scenario 3:**
- Invalid username.
- Valid password.
- Expected result: Login failed with an error message.

**Scenario 4:**
- Invalid username.
- Invalid password.
- Expected result: Login failed with an error message.

### Purpose

- Tests combinations of multiple conditions.
- Identifies missing business rules.
- Helps avoid overlooking important scenarios.

## 5. State Transition Testing (STT)

### Explanation

State Transition Testing is used to test how an application behaves when moving from one state to another because of an event or user action.

It verifies that valid transitions occur and invalid transitions are handled correctly.

### Example: Login Account Locking

Assumption: An account is locked after three consecutive failed login attempts.

Possible states:

- State 1: Account active.
- State 2: One failed attempt.
- State 3: Two failed attempts.
- State 4: Account locked.

Example transitions:

1. User enters correct credentials – Login successful; account remains active.
2. User enters an incorrect password once – Failed attempt count becomes one.
3. User enters an incorrect password twice – Failed attempt count becomes two.
4. User enters an incorrect password for the third time – Account becomes locked.
5. User attempts to log in after account locking – Access is denied.

### Purpose

- Validates application behavior across different states.
- Tests transitions caused by user actions.
- Helps identify invalid state changes and workflow errors.

## 6. When to Use These Techniques

**Equivalence Partitioning:**
Useful when an application accepts a range of input values, such as age, quantity, marks, or password length.

**Boundary Value Analysis:**
Useful when fields have minimum and maximum limits, such as password length, file size, or transaction amount.

**Decision Table Testing:**
Useful when application behavior depends on multiple conditions, such as login rules, payment processing, or discount eligibility.

**State Transition Testing:**
Useful when an application follows different states, such as account locking, order processing, and ticket booking.

## 7. Advantages and Limitations

### Advantages

- Improves functional test coverage.
- Helps identify defects in input validation and business logic.
- Reduces unnecessary test cases through systematic selection.
- Does not require knowledge of internal source code.

### Limitations

- Requires clear requirements and expected behavior.
- Cannot directly identify defects in internal code structure.
- Incorrect assumptions can lead to incomplete test coverage.
- Complex business rules may require many test scenarios.

## 8. Conclusion

Black Box Testing techniques help testers validate application functionality from the user's perspective.

Equivalence Partitioning reduces repetitive input testing, Boundary Value Analysis focuses on input limits, Decision Table Testing validates combinations of conditions, and State Transition Testing verifies application states and transitions.

Using these techniques together helps create effective test cases and improve software quality.
