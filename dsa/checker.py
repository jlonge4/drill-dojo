"""Tiny test runner used by every lesson. You don't need to edit this."""
import copy
import dis
import signal
import traceback

TIME_LIMIT = 3  # seconds per test, so an infinite loop can't hang you

_results = []


class _TooSlow(BaseException):
    pass


def _alarm(signum, frame):
    raise _TooSlow()


def t(*args, out):
    """One test case: t(input1, input2, out=expected)"""
    return args, out


def _is_stub(func):
    """True if the function body is still just `pass`."""
    return all(
        i.opname in ("RESUME", "NOP", "LOAD_CONST", "RETURN_CONST", "RETURN_VALUE")
        and i.argval in (None, 0)
        for i in dis.get_instructions(func)
    )


def _sort(value, deep):
    if not isinstance(value, list):
        return value
    if deep:
        value = [_sort(v, deep) for v in value]
    return sorted(value, key=repr)


def _same(want, have):
    """==, except tensors only need to be close (floating point is fuzzy)."""
    if type(want).__module__.startswith("torch") and hasattr(want, "shape"):
        import torch
        if not isinstance(have, torch.Tensor) or want.shape != have.shape:
            return False
        if want.is_floating_point():
            return torch.allclose(want, have.to(want.dtype), atol=1e-4, rtol=1e-4)
        return torch.equal(want, have.to(want.dtype))
    if isinstance(want, (list, tuple)):
        return (type(want) is type(have) and len(want) == len(have)
                and all(_same(a, b) for a, b in zip(want, have)))
    if isinstance(want, dict):
        return (isinstance(have, dict) and want.keys() == have.keys()
                and all(_same(want[k], have[k]) for k in want))
    return want == have


def _show(value):
    text = repr(value)
    return text if len(text) <= 400 else text[:400] + " ..."


def _run(func, args, convert, time_limit):
    has_alarm = hasattr(signal, "setitimer")
    if has_alarm:
        signal.signal(signal.SIGALRM, _alarm)
        signal.setitimer(signal.ITIMER_REAL, time_limit)
    try:
        got = func(*copy.deepcopy(args))
        if convert and got is not None:
            got = convert(got)
        return got, None
    except _TooSlow:
        return None, f"took over {time_limit}s (infinite loop?)"
    except Exception as e:
        line = traceback.extract_tb(e.__traceback__)[-1].lineno
        return None, f"{type(e).__name__}: {e} (line {line})"
    finally:
        if has_alarm:
            signal.setitimer(signal.ITIMER_REAL, 0)


def check(func, *cases, convert=None, any_order=None, uses=(), time_limit=TIME_LIMIT):
    """
    convert:   applied to your return value before comparing (e.g. list)
    any_order: "outer" ignores the order of the result list,
               "deep" also ignores the order inside nested lists
    uses:      the functions you write, when `func` is only a test driver
    time_limit: seconds per test (torch.compile tests need longer)
    """
    name = func.__name__
    mine = list(uses or [func])
    empty = [f for f in mine if _is_stub(f)]
    if empty and len(empty) == len(mine):
        print(f"  ⬜ {name}: not started")
        _results.append(False)
        return
    if empty:
        names = ", ".join(f.__qualname__ for f in empty)
        print(f"  ⬜ {name}: not finished, still just `pass`: {names}")
        _results.append(False)
        return

    for number, (args, expected) in enumerate(cases, 1):
        got, error = _run(func, args, convert, time_limit)
        want, have = expected, got
        if any_order:
            want, have = (_sort(v, any_order == "deep") for v in (want, have))
        if error or not _same(want, have):
            print(f"  ❌ {name}: failed test {number} of {len(cases)}")
            if args:
                print(f"       input:    {', '.join(map(_show, args))}")
            print(f"       expected: {_show(expected)}")
            print(f"       got:      {error or _show(got)}")
            _results.append(False)
            return
    print(f"  ✅ {name}")
    _results.append(True)


def summary():
    print(f"\n{sum(_results)}/{len(_results)} solved")
