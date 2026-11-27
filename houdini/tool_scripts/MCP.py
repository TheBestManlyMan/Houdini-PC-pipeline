import hou
import houdinimcp
import subprocess

PIPELINE_DIR = "/home/maxborg/projects/Houdini-PC-pipeline"

if hasattr(hou.session, "houdinimcp_server") and hou.session.houdinimcp_server:
    houdinimcp.stop_server()
    hou.ui.displayMessage("Houdini MCP Server stopped")
else:
    houdinimcp.start_server()
    # Spawn a gnome-terminal with `claude` running in the pipeline dir.
    # start_new_session detaches it so it survives Houdini quitting.
    subprocess.Popen(
        ["gnome-terminal", "--working-directory", PIPELINE_DIR, "--", "claude"],
        start_new_session=True,
    )
    hou.ui.displayMessage(
        "Houdini MCP Server started on localhost:9876\n"
        "Terminal with Claude Code opened."
    )