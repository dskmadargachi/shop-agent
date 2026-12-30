import rajesh_agent_linux as agent

assert agent.PRICES["a4_bw"] == 5
assert agent.PRICES["a4_colour"] == 10
s = agent.status()
assert s["version"] == agent.APP_VERSION
assert isinstance(s["printers"], list)
try:
    agent.print_file("/nonexistent/file.pdf")
    raise AssertionError("missing file must fail")
except (FileNotFoundError, RuntimeError):
    pass
print("linux agent tests: all pass, cups =", s["cups"], "printers =", s["printers"])
