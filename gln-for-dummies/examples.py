"""Small, reproducible teaching models for the gln repository.

These examples illustrate definitions and analogies; they are not implementations
or numerical proofs of the repository's advanced theorems. Python standard library
only. Run: python3 examples.py
Optional data export: python3 examples.py --json experiments.json
"""
from __future__ import annotations

import argparse
import cmath
import json
import math
import random
from collections import Counter
from pathlib import Path


def primes_up_to(limit: int) -> list[int]:
    sieve = bytearray(b'\x01') * (limit + 1)
    sieve[:2] = b'\x00\x00'
    for p in range(2, math.isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p:limit+1:p] = b'\x00' * (((limit-p*p)//p)+1)
    return [p for p in range(2, limit+1) if sieve[p]]


def elliptic_point_count(p: int) -> int:
    """#E(F_p), E: y^2=x^3-x+1, including its point at infinity.

    Only use good primes p != 2,23; the integral discriminant is -368.
    This counts points; it does not compute any discrete logarithm.
    """
    if p in (2, 23) or p not in primes_up_to(p):
        raise ValueError('A good prime is required.')
    square_counts = Counter(y*y % p for y in range(p))
    return 1 + sum(square_counts[(x*x*x-x+1) % p] for x in range(p))


def elliptic_frobenius(p: int) -> dict:
    count = elliptic_point_count(p)
    a = p + 1 - count
    alpha = (a + cmath.sqrt(a*a - 4*p))/2
    beta = alpha.conjugate()
    assert abs(alpha + beta - a) < 1e-10
    assert abs(alpha * beta - p) < 1e-9
    assert a*a <= 4*p
    assert abs(abs(alpha)/math.sqrt(p)-1) < 1e-12
    return dict(p=p, points=count, trace=a, normalized_trace=a/math.sqrt(p),
                alpha=[alpha.real, alpha.imag], beta=[beta.real, beta.imag],
                normalized_alpha=[alpha.real/math.sqrt(p),alpha.imag/math.sqrt(p)],
                inverse_factor_coefficients=[1,-a,p])


def extension_field_point_counts(p: int, a: int, max_degree: int = 5) -> list[dict]:
    """Trace recurrence, not direct construction of extension fields.

    If alpha+beta=a and alpha*beta=p, s_m=alpha^m+beta^m satisfies
    s_0=2, s_1=a, s_m=a*s_(m-1)-p*s_(m-2).
    """
    prev, current = 2, a
    rows=[]
    for m in range(1,max_degree+1):
        rows.append(dict(degree=m, trace=current, points=p**m+1-current))
        prev,current=current,a*current-p*prev
    return rows


def companion_apply(p: int, a: int, v: tuple[complex,complex]) -> tuple[complex,complex]:
    """A=[[0,-p],[1,a]], charpoly X^2-aX+p."""
    return (-p*v[1],v[0]+a*v[1])


def verify_cayley_hamilton(p: int, a: int) -> None:
    for v in [(1,0),(0,1)]:
        Av=companion_apply(p,a,v)
        AAv=companion_apply(p,a,Av)
        assert all(AAv[i]-a*Av[i]+p*v[i]==0 for i in range(2))


def cycle_modes(n: int = 8) -> list[dict]:
    """A finite Fourier/commuting-operator analogy for eigenforms."""
    rows=[]
    for k in range(n):
        mode=[cmath.exp(2j*math.pi*k*j/n) for j in range(n)]
        eigenvalue=2*math.cos(2*math.pi*k/n)
        applied=[mode[(j-1)%n]+mode[(j+1)%n] for j in range(n)]
        residual=max(abs(applied[j]-eigenvalue*mode[j]) for j in range(n))
        assert residual < 1e-12
        rows.append(dict(mode=k,eigenvalue=eigenvalue,residual=residual))
    return rows


def gaussian_covariance(samples: int = 50000) -> dict:
    """c=(1,2), d=(2,-1) are orthogonal, hence independent Gaussian readings."""
    rng=random.Random(1729)
    xs,ys=[],[]
    for _ in range(samples):
        z1,z2=rng.gauss(0,1),rng.gauss(0,1)
        xs.append(z1+2*z2)
        ys.append(2*z1-z2)
    mx,my=sum(xs)/samples,sum(ys)/samples
    varx=sum((x-mx)**2 for x in xs)/samples
    vary=sum((y-my)**2 for y in ys)/samples
    cov=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/samples
    return dict(samples=samples, theoretical_covariance=0, theoretical_variances=[5,5],
                empirical_covariance=cov, empirical_variances=[varx,vary])


def filtration() -> dict:
    weights=[-2,-1,0,0,1,3]
    thresholds=[-3+i/4 for i in range(29)]
    return dict(weights=weights, rank=len(weights), degree=sum(weights),
                normalized_rank=1, normalized_degree=sum(weights)/len(weights),
                slope=sum(weights)/len(weights),
                thresholds=[dict(t=t,tail_rank=sum(w>=t for w in weights)/len(weights))
                            for t in thresholds])


def p_adic_partial_sums(p: int = 5, terms: int = 6) -> list[dict]:
    """The real-growing sums converge p-adically to 1/(1-p)."""
    rows=[]
    total=0
    for n in range(1,terms+1):
        total+=p**(n-1)
        error_numerator=(p-1)*total+1
        assert error_numerator==p**n
        rows.append(dict(n=n,sum=total,error_numerator=error_numerator,
                         p_adic_error=p**(-n)))
    return rows


def finite_cover(n: int = 3) -> dict:
    """Monodromy of z^n=t on C*: sheet j goes to j+1 mod n."""
    permutation=[(j+1)%n for j in range(n)]
    eigenvalues=[cmath.exp(2j*math.pi*k/n) for k in range(n)]
    assert permutation == list(range(1,n))+[0]
    assert all(abs(z**n-1)<1e-12 for z in eigenvalues)
    return dict(sheets=n,permutation=permutation,
                eigenvalues=[[z.real,z.imag] for z in eigenvalues])


def p_curvature_samples() -> list[dict]:
    """On the rational function field F_p(x), D^p=0 for D=d/dx.

    For nabla=D-a/x, nabla^p(1)=prod(-a-k)*x^(-p).
    For y'=y, nabla=D-1 and nabla^p(1)=-1.
    The repository's solution-matrix recurrence has H_p=prod(a-k) for q=x,
    and H_p=1 for y'=y. The sign differs from the connection convention;
    vanishing is the same. Report both to make that distinction explicit.
    A few primes illustrate the distinction, without proving an almost-all claim.
    """
    rows=[]
    for p in [3,5,7,11,13]:
        a=pow(2,-1,p)
        c=1
        repo_h=1
        for k in range(p):
            c=c*(-a-k)%p
            repo_h=repo_h*(a-k)%p
        exp_c=pow(-1,p,p)
        assert c==0 and exp_c==p-1
        rows.append(dict(p=p,sqrt_x_Hp=repo_h,exp_x_Hp=1,
                         sqrt_x_connection_p_curvature=c,
                         exp_x_connection_p_curvature=exp_c))
    return rows


def tensor_example(p: int = 5) -> dict:
    f=elliptic_frobenius(p)
    alpha=complex(*f['alpha']); beta=alpha.conjugate()
    roots=[alpha*alpha,alpha*beta,beta*alpha,beta*beta]
    a=f['trace']
    assert abs(sum(roots)-a*a)<1e-10
    assert abs(math.prod(roots)-p**4)<1e-8
    return dict(rank=4,trace=a*a,determinant=p**4,
                eigenvalues=[[z.real,z.imag] for z in roots],
                normalized_moduli=[abs(z)/p for z in roots])


def euler_products(s: float = 2.0) -> list[dict]:
    rows=[]
    for cutoff in [5,20,100,1000,10000]:
        value=math.prod(1/(1-p**(-s)) for p in primes_up_to(cutoff))
        rows.append(dict(cutoff=cutoff,value=value))
    assert abs(rows[-1]['value']-math.pi**2/6)<2e-5
    return rows


def run() -> dict:
    fs=[elliptic_frobenius(p) for p in primes_up_to(1999) if p not in (2,23)]
    for f in fs:
        verify_cayley_hamilton(f['p'],f['trace'])
    example=elliptic_frobenius(5)
    return dict(elliptic=fs,
                extension_counts=extension_field_point_counts(5,example['trace']),
                cycle=cycle_modes(),gaussian=gaussian_covariance(),
                filtration=filtration(),p_adic=p_adic_partial_sums(),
                cover=finite_cover(),p_curvature=p_curvature_samples(),
                tensor=tensor_example(),euler=euler_products())


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json',type=Path,help='Optional path for numeric data export')
    args=parser.parse_args()
    data=run()
    print('E: y^2=x^3-x+1; point counts and Frobenius data')
    print('   p   #E(F_p)  a_p      a_p/sqrt(p)')
    for row in data['elliptic'][:10]:
        print(f"{row['p']:4} {row['points']:9} {row['trace']:4} {row['normalized_trace']:17.8f}")
    for key in ['extension_counts','gaussian','p_adic','cover','p_curvature','tensor','euler']:
        print('\n'+key+':\n'+json.dumps(data[key],indent=2))
    print('\nAll numerical and algebraic consistency checks passed.')
    if args.json:
        args.json.write_text(json.dumps(data,indent=2)+'\n')
