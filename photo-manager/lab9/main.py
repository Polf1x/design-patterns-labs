class Component:
    mediator = None
class Snapshot:
    def __init__(self, state):
        self.state = state
class Editor(Component):
    def __init__(self):
        self.filter = "нет"
    def apply(self, name):
        self.filter = name
        self.mediator.notify(self)
    def save(self):
        return Snapshot(self.filter)
    def restore(self, snapshot):
        self.filter = snapshot.state
        self.mediator.notify(self)
class Preview(Component):
    def update(self, value):
        print("Предпросмотр, фильтр:", value)
class Mediator:
    def __init__(self, editor, preview):
        self.editor, self.preview = editor, preview
        editor.mediator = preview.mediator = self
    def notify(self, sender):
        if sender is self.editor:
            self.preview.update(self.editor.filter)
class History:
    def __init__(self, editor):
        self.editor, self.items = editor, []
    def apply(self, name):
        self.items.append(self.editor.save())
        self.editor.apply(name)
    def undo(self):
        if self.items:
            self.editor.restore(self.items.pop())
editor = Editor()
Mediator(editor, Preview())
history = History(editor)
history.apply("сепия")
history.apply("ч/б")
history.undo()
