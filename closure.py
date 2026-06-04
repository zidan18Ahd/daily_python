# ============================================================
# SCENARIO 1 → return inner()
# ============================================================

def outer():

    def inner():
        x = 200
        return x

    # inner() executes immediately
    return inner()


# outer() returns VALUE returned by inner()
inner = outer()

# now:
# inner = 200

print(inner)

# OUTPUT:
# 200


# ------------------------------------------------------------
# FLOW
# ------------------------------------------------------------

# outer()
#    ↓
# inner() executes
#    ↓
# returns 200
#    ↓
# outer() returns 200
#    ↓
# inner variable stores 200


# ------------------------------------------------------------
# IMPORTANT
# ------------------------------------------------------------

# return inner
# → returns function

# return inner()
# → executes function and returns output



# ============================================================
# SCENARIO 2 → return inner
# ============================================================

# closure → technique where function + data stay attached together

def outer():

    def inner():
        print("hello")

    # returning function itself
    return inner


# outer() returns FUNCTION OBJECT
inner = outer()

# now:
# inner = function

# calling returned function
inner()

# OUTPUT:
# hello


# ------------------------------------------------------------
# FLOW
# ------------------------------------------------------------

# outer()
#    ↓
# returns inner function
#    ↓
# inner variable stores function
#    ↓
# inner()
#    ↓
# function executes
#    ↓
# prints hello



# ============================================================
# MAIN DIFFERENCE
# ============================================================

# return inner
# ----------------
# returns function itself
# function executes later


# return inner()
# ----------------
# executes immediately
# returns final output/value



# ============================================================
# MEMORY TRICK
# ============================================================

# function
# → reference to function


# function()
# → execute function NOW



# ============================================================
# WHAT IS A CLOSURE ?
# ============================================================

# A closure happens when:
#
# 1. Inner function exists
# 2. Outer function returns inner function
# 3. Inner function remembers outer variables


# Example:

def outer():

    x = 100

    def inner():
        print(x)

    return inner


a = outer()

a()

# OUTPUT:
# 100


# ------------------------------------------------------------
# WHY THIS IS CLOSURE
# ------------------------------------------------------------

# Even after outer() finished,
# inner() still remembers x = 100

# So:
#
# code + attached data
#
# stays together


# ============================================================
# CLOSURES ARE USED IN:
# ============================================================

# - decorators
# - callbacks
# - FastAPI / Flask
# - AI pipelines
# - middleware
# - caching
# - event systems
# - functional programming