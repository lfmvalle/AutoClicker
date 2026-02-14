# AutoClicker

## Identifying the window
Identify the target window by its name (or a part of it) in the [Autoclicker](src/main.py#L32) instantiation. You can use lowercase without problems.

## Registering mouse events
Register the sequence of mouse movements and clicks in the [register_actions](src/main.py#L12) function. Use `MouseAction` classes to identify movements:
- [MouseMove](src/mouse_actions.py#L16) class for mouse movements;
- [MouseClick](src/mouse_actions.py#L20) class for mouse clicks.

You can either register individual commands or a list of commands to the autoclicker object, with `register_action` and `register_actions` methods, respectively.

## Autoclicker commands
Change the pause/stop keys in [settings.py](src/settings.py). **Use lowercase characters!**