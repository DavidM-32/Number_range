Feature: Szám tartomány ellenőrzése


Scenario Outline: Number is in range
    Given the number is <number>
    And the minimum value is <min_value>
    And the maximum value is <max_value>
    When I check if the number is in range
    Then the result should be <answer>

Examples:
  | number | min_value | max_value | answer |
  | 50     | 0         | 100       | True   |
  | -5     | 0         | 100       | False  |
  | 150    | 0         | 100       | False |
  | 1      | 0         | 100       | True   |
  | 99    | 0         | 100       | True  |
  | 2.1      | 0         | 100       | True   |
  | -98    | 0         | 100       | False  |