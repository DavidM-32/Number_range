from behave import given, when, then
from src.number_range import is_in_range

@given('the number is {number:g}')
def step_given_number(context, number):
        context.number = float(number)

@given('the minimum value is {min_value:g}')
def step_given_min_value(context, min_value):
        context.min_value = float(min_value)

@given('the maximum value is {max_value:g}')
def step_given_max_value(context, max_value):
        context.max_value = float(max_value)

@when('I check if the number is in range')
def step_when_check_range(context):
        context.result = is_in_range(context.number, context.min_value, context.max_value)

@then('the result should be {expected}')
def step_then_result(context, expected):
        assert context.result == expected, f"expected {expected}, but got {context.result}" 