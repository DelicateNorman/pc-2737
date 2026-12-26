"""Independent exact arithmetic and sensitivity controls for Sections 2 and 3."""
from fractions import Fraction as F
from math import factorial


def exp_bounds(t, terms=12):
    assert 0 <= t < terms + 2
    lower = sum(t**j / factorial(j) for j in range(terms+1))
    upper = lower + (t**(terms+1)/factorial(terms+1))/(1-t/(terms+2))
    return lower, upper


def atan_bounds(x):
    s = sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(6))
    return s, s + x**13/13


def bounds(b):
    M = F(11,2)
    assert 0 < b < 1
    elo, ehi = exp_bounds(M*b)
    assert 3 < elo
    assert exp_bounds(F(5))[0] > 100
    # Test the central height upper bound with exact finite estimates.
    J = (-M/b + (1-1/F(17,5))/b**2 + 1/(1+b)
         + F(7,10)*(F(17,5)-1)/b
         + sum(1/(k*(k-b)) for k in range(1,5)) + F(1,4))
    # Check the contradiction margin when kappa >= 1/2.
    assert ehi < F(17,5)
    assert M*b/ehi > F(69,200)
    gap = F(69,200)/(4*b*b) - F(7,20)*M/2 - 2*F(121,314)
    return J, gap


def validate(b, J, gap):
    assert bounds(b) == (J,gap) and J < 0 < gap


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    assert exp_bounds(F(69,100))[1] < 2 < exp_bounds(F(7,10))[0]
    assert 16*atan_bounds(F(1,5))[0]-4*atan_bounds(F(1,239))[1] > F(314,100)
    assert sum(F(1,k**3) for k in range(1,11)) + F(1,200) < F(121,100)
    b, J, gap = F(2,9), -F(78079,1047200), F(6713,502400)
    validate(b,J,gap)
    print('height test upper bound:', J)
    print('coefficient test separation:', gap)
    for bad in [(F(1,4),J,gap),(b,-J,gap),(b,J,-gap),(b,2*J,gap)]:
        try:
            validate(*bad)
        except AssertionError:
            pass
        else:
            raise AssertionError('missed a modified certificate')
    print('four changes of parameter, signs or size rejected')
