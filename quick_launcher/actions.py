"""Action definitions for the Quick Action Launcher."""

def action_a():
    """Action A - prints a message."""
    print("✓ Action A triggered!")


def action_b():
    """Action B - prints a message."""
    print("✓ Action B triggered!")


# Action registry - maps action names to functions
ACTIONS = {
    "action_a": action_a,
    "action_b": action_b,
}


def execute_action(action_name):
    """Execute an action by name.

    Args:
        action_name: The name of the action to execute

    Returns:
        True if action was executed, False if not found
    """
    if action_name in ACTIONS:
        ACTIONS[action_name]()
        return True
    return False
