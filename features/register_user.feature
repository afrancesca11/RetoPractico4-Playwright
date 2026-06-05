# language: en
Feature: User registration on Demoblaze
  As a visitor of Demoblaze
  I want to register a new account
  So that I can access the platform

  Background:
    Given I am on the Demoblaze home page

  Scenario: Successfully register a new user with lowercase username
    When I click on the Sign up button
    And I fill in the registration form with a dynamic lowercase username and password "testpassword123456"
    And I click the Sign up submit button
    Then a success alert with message "Sign up successful." should appear

  Scenario: Registration fails when username is in uppercase
    When I click on the Sign up button
    And I fill in the registration form with the same username in uppercase and password "testpassword123456"
    And I click the Sign up submit button
    Then the success alert with message "Sign up successful." should not appear
