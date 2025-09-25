```gherkin
Feature: Home Page Login and Registration

  Scenario: Existing User Login
    Given I am on the home page
    Then I should see "Sign In"
    When I click on "Sign In"
    Then I should be on the "Customer Login" page

  Scenario: New User Registration
    Given I am on the home page
    Then I should see "Create an Account"
    When I click on "Create an Account"
    Then I should be on the "Create New Customer Account" page
```

##