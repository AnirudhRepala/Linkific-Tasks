# Valid, Invalid, Boundary and Edge Case Test Data

test_data = [
    # Valid data
    {"name": "Rahul", "email": "rahul@example.com", "age": 25},

    # Invalid data
    {"name": "", "email": "invalid-email", "age": -5},

    # Boundary values
    {"name": "A", "email": "a@example.com", "age": 18},
    {"name": "A" * 50, "email": "test@example.com", "age": 100},

    # Edge cases
    {"name": "   ", "email": None, "age": None},
    {"name": "Rahul", "email": "rahul@example.com", "age": 25}
]

for index, record in enumerate(test_data, start=1):
    print(f"Test Case {index}: {record}")