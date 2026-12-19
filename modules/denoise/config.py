def can_build(env, platform):
    # Only used in Rebel Editor on the desktop.
    # Note: Thirdparty dependency OpenImage Denoise includes oneDNN library.
    if not env["tools"] or not platform in ["linux", "macos", "windows"]:
        return False

    # Note: oneDNN doesn't support ARM64 only x86-64.
    #       OIDN needs updating to the latest version.
    if env["arch"] == "x86-64":
        return True
    elif not env["arch"]:
        # Using default architecture.
        if platform == "linux" or platform == "windows":
            # Default architecture is x86-64.
            return True
        elif platform == "macos":
            # Default architecture is ARM64.
            return False


def configure(env):
    pass
