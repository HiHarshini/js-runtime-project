from llm import explain_code, explain_error
import sys
import quickjs

# ✅ Function to run JS
def run_js(js_code):
    try:
        ctx = quickjs.Context()
        ctx.add_callable("print", print)

        ctx.eval("""
        var console = {
            log: function(...args) {
                print(args.join(" "));
            }
        };
        """)

        print("\n🚀 Running JavaScript...\n")
        ctx.eval(js_code)
        print("\n✅ Execution Successful")

    except quickjs.JSException as e:
        print("\n❌ JS Error:", e)
        explain_error(str(e))



# ✅ Dummy LLM functions (you will replace later)
def explain_code(code):
    print("Explaining code...")
    print(code)

def debug_code(code):
    print("\n🔍 Debug Mode\n")
    print("Code:\n", code)
    run_js(code)

# ✅ ✅ MAIN ENTRY POINT (ADD YOUR LOGIC HERE)
if __name__ == "__main__":

    # ✅ Check arguments
    if len(sys.argv) < 3:
        print("Usage: python main.py <mode> <file>")
        print("Modes: run | explain | debug")
        sys.exit(1)

    # ✅ Your logic starts here
    mode = sys.argv[1]
    file = sys.argv[2]

    # ✅ Read JS file
    with open(file, "r") as f:
        code = f.read()

    # ✅ Mode handling
    if mode == "run":
        run_js(code)

    elif mode == "explain":
        explain_code(code)

    elif mode == "debug":
        debug_code(code)

    else:
        print("Invalid mode. Use: run / explain / debug")
