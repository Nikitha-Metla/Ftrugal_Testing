# Q3 — Locators and Prompting

HTML elements in the assignment:

```html
<input type="password" name="pwd" data-testid="password-input">
<button type="submit" data-testid="signup-btn">Create account</button>
<span class="msg msg--error" role="alert">
  Password must be at least 8 characters
</span>
```

## (a) CSS and XPath locators

| Element | CSS selector | XPath |
|---|---|---|
| Password field | `input[data-testid='password-input']` | `//input[@data-testid='password-input']` |
| Submit button | `button[data-testid='signup-btn']` | `//button[@data-testid='signup-btn']` |
| Error message | `span[role='alert']` | `//span[@role='alert']` |

I would generally choose CSS selectors for these elements because they are concise, readable and use stable attributes. The `data-testid` attributes are especially useful because they are intended for reliable test identification. XPath is useful when a locator needs to navigate relationships between elements or match text.

## (b) Prompt for an AI assistant

**Prompt:**

You are an experienced QA automation engineer. Generate functional test cases for the following sign-up form.

Context:
- The form contains an email input with id `email`.
- The password input has `data-testid="password-input"`.
- The submit button has `data-testid="signup-btn"`.
- An error message is displayed in an element with `role="alert"`.
- The displayed password rule says: “Password must be at least 8 characters”.

Tasks:
1. Create positive, negative, boundary and empty-field test cases.
2. Cover valid and invalid email formats.
3. Cover password values below 8 characters and at least 8 characters.
4. Check that the submit button can be used and that validation feedback is understandable.
5. Do not assume password rules that are not provided. Clearly label any additional assumptions.
6. Do not invent backend behaviour or success messages that are not specified.

Output format:
Provide a Markdown table with Test Case ID, Scenario, Test Data, Steps, Expected Result, Test Type and Priority. Include at least 10 test cases. After the table, list any requirement gaps that should be clarified with the product owner.

Review the generated cases for duplicates and make sure each expected result is testable.
