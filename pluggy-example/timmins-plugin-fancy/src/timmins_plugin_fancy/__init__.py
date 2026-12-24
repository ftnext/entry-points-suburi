from timmins import hookimpl


def excl_display(text: str):
    print("!!!", text, "!!!")


@hookimpl
def get_display():
    return excl_display
