import pluggy

hookspec = pluggy.HookspecMarker("timmins")
hookimpl = pluggy.HookimplMarker("timmins")


class Hooks:
    @hookspec(firstresult=True)
    def get_display(self):
        pass


def hello_world():
    pm = pluggy.PluginManager("timmins")
    pm.add_hookspecs(Hooks)
    pm.load_setuptools_entrypoints("timmins.display")

    display = pm.hook.get_display() or print
    display("Hello, World!")
