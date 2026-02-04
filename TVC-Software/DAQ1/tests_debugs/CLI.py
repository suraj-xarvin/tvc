from prompt_toolkit import prompt
from prompt_toolkit.completion import Completer, Completion
from prompt_toolkit.auto_suggest import AutoSuggestFromHistory
from prompt_toolkit.history import InMemoryHistory


class MultiArgCompleter(Completer):
    def __init__(self):
        self.suggestions = {
            'name': ['Alice', 'Bob', 'Charlie'],
            'age': ['18', '25', '30'],
            'city': ['New York', 'London', 'Paris'],
            'country': ['USA', 'UK', 'France'],
            'occupation': ['Engineer', 'Teacher', 'Doctor']
        }

    def get_completions(self, document, complete_event):
        input_text = document.text_before_cursor
        input_parts = input_text.split()

        if len(input_parts) == 0:
            # No input yet, suggest the first argument
            suggestions = list(self.suggestions.keys())
        elif len(input_parts) == 1:
            # Suggest values for the 'name' argument
            suggestions = self.suggestions['name']
        elif len(input_parts) == 2:
            # Suggest values for the 'age' argument
            suggestions = self.suggestions['age']
        else:
            # Default values for remaining arguments
            default_values = {
                'city': 'New York',
                'country': 'USA',
                'occupation': 'Engineer'
            }

            # Get the last argument
            last_arg = input_parts[-1]

            if last_arg in self.suggestions:
                # Suggest values for the corresponding argument
                suggestions = self.suggestions[last_arg]
            else:
                # Check if only two arguments are entered
                if len(input_parts) == 3:
                    # Suggest default values for remaining arguments
                    suggestions = [default_values.get(arg, '') for arg in list(self.suggestions.keys())[2:]]
                else:
                    # No suggestions for other arguments
                    suggestions = []

        # Filter suggestions based on the current input
        current_input = input_parts[-1] if input_parts else ''
        filtered_suggestions = [s for s in suggestions if s.startswith(current_input)]

        # Generate completions based on filtered suggestions
        for suggestion in filtered_suggestions:
            yield Completion(suggestion, start_position=-len(current_input))


# Create a history object
history = InMemoryHistory()

# Prompt for multiple arguments in a single line with auto-suggestions and auto-selection
input_prompt = prompt('Enter arguments: ', completer=MultiArgCompleter(), auto_suggest=AutoSuggestFromHistory(), history=history)

# Split the input into individual arguments
arguments = input_prompt.split()

# Print the entered arguments
for arg in arguments:
    print(arg)
