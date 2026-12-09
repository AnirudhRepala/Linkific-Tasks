# Functional Testing and End-to-End Testing

## 1. Introduction

Functional Testing is a software testing technique used to verify whether an application's features work according to the specified functional requirements.

It focuses on validating application behavior by providing inputs and checking whether the expected outputs are produced.

End-to-End (E2E) Testing verifies complete user workflows from beginning to end and ensures that different application components work together correctly.

## 2. Objectives of Functional Testing

- Verify that application features work according to requirements.
- Validate input, processing and output.
- Identify functional defects.
- Ensure that users can perform their intended operations.
- Verify application behavior under different scenarios.

## 3. Types of Functional Testing

### Smoke Testing

Smoke Testing is performed after a new build or deployment to verify that the basic and critical functionalities of an application are working correctly.

**Example:** Checking whether the homepage loads, login works, products can be searched and items can be added to the cart.

### Sanity Testing

Sanity Testing is performed after a specific change or bug fix to verify that the affected functionality works correctly.

**Example:** Verifying product search functionality after a search-related bug has been fixed.

### Regression Testing

Regression Testing is performed after code changes, bug fixes or new feature implementations to ensure that existing functionalities continue to work correctly.

**Example:** Checking whether login, product search, and cart functionality still work after a shopping cart update.

### Re-testing

Re-testing is performed to verify whether a previously reported defect has been fixed successfully.

**Example:** Testing a login issue again after the developer has corrected the defect.

### User Acceptance Testing (UAT)

User Acceptance Testing is performed to verify whether the application meets business requirements and user expectations before release.

**Example:** Verifying whether a customer can complete the expected shopping workflow.

## 4. End-to-End Testing Approach

End-to-End Testing verifies complete application workflows involving multiple features and components.

### E-commerce Workflow

1. Open the application.
2. Search for a product.
3. Select a product.
4. View product details.
5. Add the product to the cart.
6. Review the cart.
7. Proceed to checkout.
8. Verify the order summary.

### Email Workflow

1. Open Gmail.
2. Log in to the account.
3. Open the inbox.
4. Compose an email.
5. Save an email as a draft or send a test email.
6. Search for an email.
7. Verify the message in the appropriate folder.
8. Log out.

### Hotel Booking Workflow

1. Open Booking.com.
2. Enter a destination.
3. Select check-in and check-out dates.
4. Enter guest details.
5. Search for hotels.
6. Apply filters.
7. Select a hotel.
8. Review room details and cancellation policies.
9. Navigate to the guest details page.

## 5. Important Functional Features to Test

- Login and Logout
- Search Functionality
- Forms and Validations
- Filters and Sorting
- File Upload and Download
- Print Functionality

## 6. E2E Testing Scenarios

E2E test scenarios were prepared for three applications:

### Amazon
- Product search
- Product details
- Product filtering and sorting
- Add to cart
- Update cart quantity
- Remove products
- Checkout navigation

### Gmail
- Login
- Compose email
- Save drafts
- Send email
- Search emails
- Reply to emails
- Delete emails
- Logout

### Booking.com
- Hotel search
- View hotel details
- Apply filters
- Sort results
- Change travel dates
- Check room availability
- Review cancellation policies

A total of 30 E2E test scenarios were designed across these applications.

## 7. Regression Testing Approach

Regression testing ensures that existing functionalities continue working after application changes.

The sample regression suite covers:

- Login and authentication
- Product search and navigation
- Product details
- Shopping cart operations
- Checkout functionality
- Required field validations
- Order summary verification

A total of 15 sample regression test cases were prepared.

## 8. Test Execution Process

The test execution process involves:

1. Reviewing the test scenarios.
2. Preparing the test environment.
3. Executing test cases.
4. Recording actual results.
5. Comparing actual results with expected results.
6. Assigning execution status.
7. Reporting defects.
8. Re-testing fixed defects.

### Test Execution Status

- **Pass:** Actual result matches expected result.
- **Fail:** Actual result differs from expected result.

## 9. Defect Reporting

When an application does not behave as expected, the issue should be reported as a defect.

A defect report should include:

- Defect ID
- Defect Title
- Steps to Reproduce
- Expected Result
- Actual Result
- Severity
- Priority
- Status
- Screenshot or supporting evidence

## 10. Difference Between Testing Types

- Smoke Testing: Checks whether the overall build is stable enough for further testing.
- Sanity Testing: Checks specific changes or bug fixes.
- Regression Testing: Checks whether existing features still work after changes.
- Re-testing: Verifies whether a previously reported defect has been fixed.
- UAT: Verifies whether the application meets business and user requirements.

## 11. Conclusion

Functional Testing and End-to-End Testing help verify application features and complete user workflows.

Smoke, sanity, regression, and re-testing help maintain application stability and identify defects at different stages of development.

A structured testing approach improves application reliability and helps ensure that the software meets functional requirements and user expectations.
