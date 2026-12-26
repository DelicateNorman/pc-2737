---
title: "A continuum of rotating patch profiles through order nine and the first correction at a corner"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-2737"
---

# Results

Consider [PC-2737](https://openrsi.foundation/openrsi-physics/commons/p/PC-002737/). On $\mathbb T=\mathbb R/(2\pi\mathbb Z)$ take a bounded even profile $g$, nonincreasing on $[0,\pi]$, positive except at $\pi$, and tending to its value zero there. For $0\le\mu\le1/2$ write
$$
 \lambda=2\mu,\qquad Q(z)=\int_0^z e^{-\lambda s}\,ds,\qquad
 G(x,z)=-\frac1{4\pi}\log[2(\cosh z-\cos x)] .
$$
Put
$$
 \Psi(x,z)=\int_{-\pi}^{\pi}\!\int_0^{g(y)} e^{-\lambda s}
       [G(x-y,z-s)-G(\pi-y,-s)+z/(4\pi)]\,ds\,dy ,
$$
$$
   A=\Psi_z(\pi,0),\qquad \kappa=\lambda A,\qquad
   T(x,z)=\Psi(x,z)-A Q(z).
$$
A fixed profile satisfies $T(x,g(x))=0$ everywhere.

**Theorem 1.** For $0\le\mu\le1/9$ there is a compact connected set of pairs $(\mu,g)$ of continuous fixed profiles projecting onto this entire interval, in the product of the usual parameter topology and the uniform norm. On this set $g(0)<11/2$ and $\kappa<1/2$. In particular there are continuous profiles also at $m=9,10,11$ with $\mu=1/m$.

**Theorem 2.** For every continuous fixed profile in the question, for **all** $0\le\mu\le1/2$,
$$
        \lim_{d\downarrow0}|\log d|
            \left(\frac{g(\pi-d)}d-1\right)
                           =\pi(\kappa-1/4).                       \tag{1}
$$
Consequently any profile at a positive parameter lies strictly above any profile at zero sufficiently near the endpoints. If a family on an interval starting at zero is ordered pointwise in the parameter in one common direction, then necessarily $g_{\mu_1}(x)\le g_{\mu_2}(x)$ for every $x$ whenever $\mu_1<\mu_2$. Its values of $\kappa$ must be nondecreasing as well. Section 7 gives a uniform compactness result as $\mu\to0$.

We use Huang, Tong and Zheng [1], who give existence through $\mu=1/12$ and a corner slope estimate in that range. See in particular their Remark 5.8 and Appendix C. For existence we use their fixed point construction, with new bounds on the central height and on the coefficient $\kappa$ in the vertical derivative test. We also treat the parameter as a variable in that construction. For the corner correction we give a separate local proof, related to the right-angle blow-up analysis in [2]. No regularity besides continuity and the assumptions of the question is imposed in Theorem 2. Connectedness alone does not supply a continuous selection. Existence throughout the remaining interval, global ordering and the requested continuous selection remain unresolved here.

# Central height bound

Write $H=g(0)$ and let $\alpha(s)$ be the half-width of $\{y:g(y)>s\}$ for $0<s<H$, extended by zero for $s>H$. The kernel is locally logarithmic with locally integrable first derivatives, so $\Psi$ is $C^1$. As in [1, (2.14)],
$$
 A=\frac1{4\pi}\int_0^H e^{-\lambda s}
        \int_{-\alpha(s)}^{\alpha(s)}
                \left(1+\frac{\sinh s}{\cosh s+\cos y}\right)dy\,ds.
                                                                    \tag{2}
$$
Thus $0<A\le Q(H)$ by integration over the full circle, and $0\le\kappa<1$.

We prove that
$$
    0\le\lambda\le 2/9,\quad H\le M:=11/2
                           \quad\Longrightarrow\quad T(0,M)<0.      \tag{3}
$$
This supplies the strict height bound for the map of [1, Proposition 3.1]. Write $f(s)=\log(1+e^s)$ and $l(s)=-\log(1-e^{-s})$ for $s>0$, with $f(0)=\log2$. Bounding the central kernel from above by its value at $y=0$ and the integrand of (2) from below there gives
$$
 T(0,M)\le\frac1\pi\int_0^M e^{-\lambda s}\alpha(s)J(s)\,ds,\quad
 J(s)=f(s)+l(M-s)-Q(M)f'(s).
$$
Indeed $M+\log[(\cosh s+1)/(\cosh(M-s)-1)]=2f(s)+2l(M-s)$ and $1+\tanh(s/2)=2f'(s)$. This is the central test in [1, Section 3.1]. The function $J$ is strictly convex since $f''>0$, $f'''\le0$ and $l''>0$. Moreover $J(0)<0$ since $f(0)+l(M)<1$ and $Q(M)>3$. Thus it changes sign only once, from negative to positive. Since $\alpha$ is nonincreasing and positive on an initial interval, it suffices to have $\int_0^M e^{-\lambda s}J(s)\,ds<0$.

Integrating $f'$ by parts gives
$$
 e^{\lambda M}\int_0^M e^{-\lambda s}J(s)\,ds
  =\int_0^M\left[-e^{-\lambda s}(f(M)-f(s))
                       +e^{\lambda s}(f(0)+l(s))\right]ds .
$$
The right side increases with $\lambda$. Evaluate at $b=2/9$. Using $f(M)\ge M$, $f(s)\le s+e^{-s}$ and the series of $l$ yields the upper bound
$$
  -\frac M b+\frac{1-e^{-bM}}{b^2}
      +\frac1{1+b}+(\log 2)\frac{e^{bM}-1}{b}
      +\sum_{k=1}^\infty\frac1{k(k-b)} .
$$
Use $e^{11/9}<17/5$, $\log 2<7/10$ and bound the tail after four by $\sum_{k>4}1/(k(k-1))=1/4$. The resulting rational bound is $-78079/1047200<0$. The exponential bounds here follow, for instance, by summing its Taylor series through degree eight and bounding the tail geometrically. This proves (3).

# Bounding the coefficient at a fixed point

At this step assume only that $H\le M$, $0<\lambda\le2/9$ and $T(0,H)=0$. We prove
$$
                              \kappa<1/2 .                         \tag{4}
$$
The prior bound $\kappa\le 1-e^{-\lambda M}$ can exceed $1/2$. Put
$$
 B=\frac1\pi\int_0^H e^{-\lambda s}\alpha(s)\,ds,\quad
 m=\frac{\int_0^H s e^{-\lambda s}\,ds}{Q(H)}
                   =\frac1\lambda-\frac H{e^{\lambda H}-1}.
$$
Expanding the Poisson kernel in (2), or integrating directly, gives
$$
 B-A=\frac1\pi\int_0^H e^{-\lambda s}
              \arg(1+e^{-s+i\alpha(s)})\,ds
             \le \frac1\pi\int_0^\infty\arcsin(e^{-s})\,ds
             =\frac{\log 2}{2}.                                 \tag{5}
$$
The argument is the principal one and the inequality follows from the tangent to a circle centered at $1$. The last integral becomes $-\int_0^{\pi/2}\log(\sin u)\,du$ by substitution and parts, which evaluates by the double angle identity.

The central logarithm can be integrated more sharply in angle than in (3). The kernel times $4\pi$ at the top is
$$
 H+\log\frac{\cosh s+\cos y}{\cosh(H-s)-\cos y}
 =2s+2\log|1+e^{-s+iy}|-2\log|1-e^{s-H+iy}|.
$$
Each log has a cosine series whose $k$-th coefficient has modulus $e^{-kz}/k$ for $z=s$ or $H-s$. Integration over the symmetric angular interval gives a further factor of modulus at most $2/k$. Hence, also using that $\alpha$ is nonincreasing,
$$
 A Q(H)=\Psi(0,H)\le\frac1\pi\int_0^H s e^{-\lambda s}\alpha(s)\,ds
                       +\frac{2\zeta(3)}{\pi}
                   \le Bm+\frac{2\zeta(3)}{\pi}.                 \tag{6}
$$
The series estimates are integrated on $0<s<H$ and are absolutely summable after angular integration. The last inequality is the nonpositive covariance of $s$ with $\alpha(s)$ under the normalized exponential weight.

Suppose $\kappa\ge1/2$. By (2), $t=\lambda H\in[\log2,11/9]$. Then
$$
 A(Q(H)-m)\ge \frac{e^{-t}}{2\lambda^2}
                        \left(\frac{t}{1-e^{-t}}-1\right)
                 \ge \frac{t e^{-t}}{4\lambda^2}.
$$
Here $(t/2)\coth(t/2)\ge1$. On this interval $te^{-t}>69/200$ by checking the endpoints. Yet (5)–(6) imply
$$
 A(Q(H)-m)\le m\,\frac{\log2}{2}+\frac{2\zeta(3)}{\pi}
        <\frac{11}{4}\frac7{20}+\frac{2(121/100)}{314/100},
$$
using $m\le H/2$, $69/100<\log2<7/10$, $\pi>3.14$ and $\zeta(3)<1.21$ (sum ten terms plus the integral tail). The lower bound with $\lambda\le2/9$ exceeds this upper bound by at least $6713/502400$. This contradiction proves (4).

# Existence and continuation

We explain the use of [1] in detail since its final regularity result assumes a smaller parameter interval. The symbol $\lambda$ in the present note means $2\mu$, distinct from the lower barrier constant of [1].

## Fixed point map

Let $I=[0,1/9]$ in the parameter $\mu$. By [1, Propositions 2.1 and 2.2], for $|x|<\pi$ one can solve uniquely for $z>0$ in
$$
          F(x,z):=\Psi(x,z)/z=A\,Q(g(x))/g(x).
$$
Set $\mathcal R_\mu(g)(x)=z$ and take its endpoint value to be zero. The left side strictly decreases in $z$ and decreases in $x$ on $[0,\pi]$. The output is strictly decreasing on $[0,\pi]$. At $x=0$, (3) implies $\mathcal R_\mu(g)(0)<M$ whenever $g(0)\le M$, since $Q(z)/z$ is nonincreasing. In particular [1, Proposition 3.1] holds with the present $M$ and $\mu_0=1/9$.

Let $u(x)=\pi^2-x^2$ on $[-\pi,\pi]$. By [1, Propositions 3.2, 3.3 and Remarks 3.2, 3.3] one can choose common upper and lower barrier constants $D\ge1$ and $0<d\le1$ with $d\pi^2\le M\le D\pi^2$. For any profile between $du$ and $\min(Du,M)$, at every interior point of equality with the upper barrier the output is strictly smaller, and at every interior contact with the lower barrier it is strictly larger. Indeed the contact at height $M$ follows from (3). The uniform range for the other upper barrier in [1, Remark 3.2] includes $\mu\le3/(4M)$, and here $1/9<3/(4M)$. The lower barrier in [1, Proposition 3.3] works for all $\mu$ of the problem.

Take the compact convex set $W$ in $L^2(\mathbb T)$ of even nonincreasing profiles on the half-circle between these barriers, using the lower semicontinuous representative as in [1, Section 4]. On $[0,\pi)$ this uses limits from the right. Compactness follows by monotone selection and dominated convergence. Clip the output of $\mathcal R_\mu$ between the two barriers, obtaining $K(\mu,g)$ on $I\times W$ with values in $W$. The output before clipping is right continuous by strict monotonicity of $F$ in $z$ and continuity of the input from the right. Thus equality in $L^2$ of a fixed point gives pointwise equality. The strict contact tests make clipping inactive at any fixed point.

The map $K$ is jointly continuous. Indeed for convergent inputs take a subsequence along which the profiles converge almost everywhere. For each fixed $x$ and $z>0$ the potential and (2) converge by dominated convergence, since the singularities are locally integrable on the common strip and the subgraphs converge almost everywhere. At each interior $x$ of convergence of the profiles the defining equation now gives convergence of its unique root by bracketing with two fixed positive heights. Dominated convergence after clipping gives convergence in $L^2$. The same argument applies to every subsequence.

## Every fixed point obtained this way is continuous

We check the strict vertical derivative condition at any point with $0<x<\pi$, $0<z<H$, $x=\alpha(z)$ and $T(x,z)=0$:
$$
                              T_z(x,z)<0.                         \tag{7}
$$
For $\mu=0$ this follows from the strict $F_z<0$ in [1, Proposition 2.1]. For $\mu>0$ and $x\le\pi/2$, [1, Proposition 5.1, (5.2)–(5.5)] applies with no smallness condition on $\mu M$. In that notation $\kappa_*=\lambda z/(e^{\lambda z}-1)$ and
$$
 \Psi_z(x,z)-\kappa_*F(x,z)
   \le -\delta(1-\kappa_*)A\,Q(z)/z<0,
$$
with $\delta>0$ for $x>0$. Here $\kappa_*F(x,z)=A e^{-\lambda z}$.

For $x\ge\pi/2$ use [1, Lemma 5.4 and the first estimate on p. 75]. Before using any smallness of $\mu M$ the estimate there is
$$
 \Psi_z(x,z)-F(x,z)
       \le -\frac1{2z}\int_0^z s e^{-\lambda s}\,ds
       = -\frac1{2\lambda}\left(\frac{Q(z)}z-e^{-\lambda z}\right).
$$
Indeed the angular kernel integral in Lemma 5.4 is at least $\pi$ on $0<s<z$, since $[x-\alpha(s),x+\alpha(s)]$ contains $[0,\pi]$. Its three terms with that lower bound combine into the integral displayed above. Substitution of $F(x,z)=A Q(z)/z$ gives
$$
             T_z(x,z)\le \left(A-\frac1{2\lambda}\right)
                        \left(\frac{Q(z)}z-e^{-\lambda z}\right)<0
$$
by (4). This is where we replace the general upper bound of [1, Proposition 5.2] by an estimate using the fixed point equation at the center.

A jump at $x$ would give two distinct roots of $T(x,\cdot)$ at the one-sided limits, by continuity of $T$. Each intermediate height, including both limits, has inverse label $x$ by strict decrease of $g$. The roots lie in $(0,H)$, because of strict decrease and the lower barrier. But by (7) every root on that interval of heights would cross strictly downward, an impossibility for two roots. There is no jump at zero by the representative convention, nor at $\pi$ by the barriers. Thus every fixed point of $K$ solves the problem with a continuous profile. In the interior the usual implicit function theorem also gives $C^1$ regularity. At $x=0$ one has $\Psi_z(0,H)\le0$ by the angular integral of the Poisson kernel centered on $[-\alpha(s),\alpha(s)]$, whose average there is at least one for lag $H-s>0$. Thus $T_z(0,H)<0$ too.

## A connected set projecting onto $I$

The fixed set $Z=\{(\mu,g):K(\mu,g)=g\}$ is compact in $I\times W$. Each end slice is nonempty by Schauder. Some component must meet both. Here is the standard continuation argument. Otherwise the compact set $Z$ splits into two disjoint compact subsets $Z_0,Z_1$ containing the left and right end slices respectively. For clarity, in a compact metric space a component is the intersection of the clopen sets containing a point. Indeed, that intersection, if disconnected, splits into two separated compact parts. Cover them by disjoint open neighborhoods and use compactness to find a finite intersection of the clopen sets inside the union of the neighborhoods. Its part in the neighborhood of the point is itself clopen, a contradiction. This characterization first separates any point of the left slice from the compact right slice by finitely many clopen sets, then a finite cover of the left slice gives the claimed split.

Choose a continuous scalar function $\tau$ on $I\times W$ equal to $1$ on $Z_0$ and $-1$ on $Z_1$, for instance by using distances to those two sets. The continuous self-map
$$
       (\mu,g)\longmapsto
       \big(\operatorname{proj}_I(\mu+\tau(\mu,g)),\,K(\mu,g)\big)
$$
would have no fixed point, contradicting Schauder on the compact convex product. So the required component exists.

On $Z$ the $L^2$ topology of the profiles agrees with uniform convergence. Indeed $L^2$ convergence of monotone profiles to a continuous profile gives pointwise convergence away from the endpoints by bracketing with local averages. At $\pi$ all profiles vanish. At zero pass to a subsequence along which the heights converge. The limiting height $H_*$ is at least $g(0)$ by monotonicity and interior convergence, and $T(0,H_*)=0$ by convergence of the potentials. Here convergence at moving evaluation points follows by local integrability of the log with uniformly small integrals on small disks, and dominated convergence off them. For the limit profile $T_z(0,z)<0$ for all $z\ge g(0)$ by the same Poisson kernel average used above. Thus $H_*=g(0)$. A finite partition and monotonicity now give uniform convergence. This proves Theorem 1.

# A right-angle limit for any continuous fixed profile

We now use only continuity and the assumptions of the question. In particular we do not assume that the profile came from Section 4. Write $u=\pi-x$ locally about the corner, $b(u)=g(\pi-u)$, and
$$
                   W(u,z)=T(\pi-u,z)\qquad(z\ge0).
$$
The function $b$ is even and nondecreasing for positive $u$. Extend $W$ to $z<0$ by taking $T(\pi-u,z)$ there and subtracting the function of $z$ with second derivative $e^{-\lambda z}$ and zero value and derivative at zero. Then $W$ is even in $u$, is $C^1$, and vanishes together with its gradient at the origin. In a neighborhood of zero it satisfies
$$
             \Delta W=e^{-\lambda z}
                         \big(\kappa-1+{\bf1}_{z>b(u)}\big).        \tag{8}
$$
Indeed the cylindrical kernel has negative Laplacian a unit point mass, and the extension introduces no line term.

## Signs of the two regions

For $z\ge0$, the potential $\Psi(x,z)$ is maximal at $x=0$ and minimal at $\pi$. This follows on each horizontal source layer by integrating the even decreasing angular kernel over the shifted interval of length $2\alpha(s)$. At $z=0$ there is a constant $c>0$ depending on the profile such that
$$
                          W(u,0)\ge c u^2                         \tag{9}
$$
near zero. In fact for any layer with $0<\alpha(s)<\pi$ the second derivative of its angular integral at $x=\pi$ equals $G_x(\pi+\alpha(s),-s)-G_x(\pi-\alpha(s),-s)>0$. On a fixed compact nontrivial height interval inside $(0,H)$ these widths are bounded away from both endpoints by continuity of the profile. Restrict to those layers and use nonnegativity of the increments on the others.

In $0<z<g(x)$ we have $\Delta T=(\kappa-1)e^{-\lambda z}<0$. Since $T$ is zero on the upper graph and nonnegative at $z=0$, it is strictly positive inside. Above the graph $T$ is subharmonic and strictly negative. Indeed $T(0,H)=0$ and $T_z(0,z)<0$ for $z\ge H$ by the centered kernel average of Section 4, valid for any profile with this height. Therefore $T(x,z)<0$ at all $z>H$, so the maximum principle down to the graph proves the assertion. In particular $W(0,z)<0$ for $z>0$ near zero.

## Quadratic term from outer annuli

Write $(u,z)=r(\sin\theta,\cos\theta)$ with angle from the positive vertical. For small $\rho>0$ let $\beta(\rho)\in(0,\pi/2)$ be the angle of the graph $z=b(u)$ on the right half of the circle of radius $\rho$. It is unique because $b$ is continuous and nondecreasing. On that circle the indicator in (8) is the arc $|\theta|<\beta(\rho)$. Fix a small $\rho_0>0$. We claim
$$
 \begin{aligned}
 W(u,z)&=D(r)(u^2-z^2)+O(r^2),\\
 \nabla W(u,z)&=2D(r)(u,-z)+O(r),\\
 D(r)&=\frac1{4\pi}\int_r^{\rho_0}\sin(2\beta(\rho))\,\frac{d\rho}{\rho}.
 \end{aligned}                                                    \tag{10}
$$

Here are details, also useful for the sharper limit below. Write $W$ as the logarithmic potential of its bounded Laplacian on the disk of radius $\rho_0$ plus a harmonic function. Subtract the affine Taylor terms at zero. For $X=(u,z)$, $Y=\rho(\sin\varphi,\cos\varphi)$ with $\rho>2r$, the kernel $\log|X-Y|/(2\pi)$ after this subtraction is
$$
      -\frac{r^2}{4\pi\rho^2}\cos(2\theta-2\varphi)+O(r^3/\rho^3).
$$
The differentiated remainder is $O(r^2/\rho^3)$. On integration the sine part vanishes by evenness, and the cosine coefficient of the right side of (8), integrated against $\cos(2\varphi)$, is $\sin(2\beta(\rho))+O(\rho)$. The remainder and the error in this coefficient cost $O(r^2)$ for values and $O(r)$ for gradients. So does changing the lower cutoff from $2r$ to $r$. The near disk $\rho<2r$ has those same bounds by rescaling, since the log difference and the inverse distances at both singular points are locally integrable. The harmonic part after subtraction also has those bounds. This proves both estimates, taking the gradient of the kernel at fixed $X$ before splitting the integral.

## Excluding bounded $D$

Suppose $D$ stays bounded. Then $\sin(2\beta(\rho))\to0$ as $\rho\downarrow0$. Indeed $\beta$ is uniformly continuous in $\log\rho$ near zero. Both coordinates $\rho\sin\beta,\rho\cos\beta$ of the crossing point are nondecreasing with $\rho$. For $\rho_1<\rho_2$ the Euclidean distance between the two crossing points is thus at most $\sqrt{\rho_2^2-\rho_1^2}$, proving the stated continuity after normalization. The nonnegative integrand in (10) is integrable on the logarithmic scale, hence tends to zero, and by continuity $\beta$ tends to either $0$ or $\pi/2$.

By (10) the rescalings $W(rX)/r^2$ are locally uniformly bounded and equicontinuous as $r\to0$. Take a locally uniform limit $V$ along a subsequence. If $\beta\to\pi/2$, every fixed point in the open upper half-plane eventually lies above the rescaled graph. Hence $V\le0$ there, contradicting (9) by continuity on the horizontal axis. If $\beta\to0$, the limit is nonnegative in the upper half-plane away from its vertical axis and therefore throughout that half-plane. But $V(0,z)\le0$ for positive $z$, and by (8) and dominated convergence $\Delta V=\kappa-1<0$ there in distributions. This contradicts the minimum principle. We have proved $D(r)\to\infty$.

At the graph (10) now forces $\cos(2\beta(r))\to0$. Thus
$$
       \frac{b(d)}d\to1,\qquad
       D(r)\sim\frac{|\log r|}{4\pi}.                             \tag{11}
$$

# The diagonal correction

Let $W_0$ solve the equation with the limiting angular source
$$
        \Delta W_0=\kappa-1+{\bf1}_{|\theta|<\pi/4}.
$$
Use the explicit form
$$
        W_0=r^2\big(c_0\cos(2\theta)\log r+B(\theta)\big),
                    \qquad c_0=\frac1{4\pi}.
$$
Indeed the equation for $B$ is
$$
         B''+4B=\kappa-1+{\bf1}_{|\theta|<\pi/4}-4c_0\cos(2\theta).
$$
For clarity we compute the normalization from this equation independently of the cone formula in [2]. The indicator has integral $1$ against $\cos(2\theta)$ and the squared cosine integrates to $\pi$ on the full circle. Thus the right side has zero sine and cosine moments at frequency two, so an even periodic $C^1$ solution exists by the elementary forced oscillator formula. The resulting $W_0$ has zero value and gradient at zero and no singular source at zero or at the rays. For $|\theta|\le\pi/4$ we have
$$
           B(\theta)=\kappa/4-c_0\theta\sin(2\theta)
                              +C\cos(2\theta)
$$
for some $C$. Thus $W_0(d,d)=2d^2(\kappa/4-1/16)$.

We claim $W(d,d)-W_0(d,d)=o(d^2)$. Apply the same potential decomposition as in (10) to $W-W_0$. Its bounded Laplacian tends to zero in angular $L^1$ on shrinking circles by (8) and (11). On the diagonal the quadratic harmonic term of the even harmonic remainder vanishes, as does the integrated quadratic kernel term on every outer annulus. With $r=\sqrt2 d$ and $\epsilon(\rho)$ the angular $L^1$ norm of this Laplacian, the outer kernel remainder divided by $r^2$ is bounded by
$$
             C r\int_{2r}^{\rho_0}\epsilon(\rho)\frac{d\rho}{\rho^2}
                          \longrightarrow0 .
$$
The near part after affine subtraction and division by $r^2$ tends to zero by rescaling and dominated convergence. The scaled sources tend to zero away from the two limiting rays and the scaled kernel is integrable there and on the whole fixed disk. This proves the claim.

Finally the gradient estimate of (10) and (11) gives
$$
    W_z(d,z)\sim-\frac{d|\log d|}{2\pi}
$$
uniformly between $z=d$ and $z=b(d)$. Apply the mean value formula between those heights, using $W(d,b(d))=0$, to obtain
$$
      b(d)-d=\frac{d}{|\log d|}\left(\pi(\kappa-1/4)+o(1)\right).
$$
This proves (1). Since $A>0$, a positive parameter gives strictly larger correction than the zero parameter. For any ordered pair the coefficients must be ordered weakly in the same direction by the limit. This proves Theorem 2.

# Compactness at zero

The two theorems also give the following convergence statement without assuming an initial choice of solution branch.

**Corollary.** Every uniformly bounded sequence of continuous fixed profiles with $\mu\to0$ has a subsequence converging uniformly to a continuous fixed profile at zero. In particular if such a sequence is pointwise monotone, it converges uniformly, and a bounded pointwise ordered selection for $0<\mu\le1/9$ has a continuous extension at the parameter zero. Here continuity is asserted only at zero.

First the heights are eventually below $M=11/2$. Otherwise along a subsequence they approach some finite $M'\ge M$. The test of Section 2 with the height itself in place of $M$ still gives strict negativity for this subsequence, contradicting the central equation. Indeed the unweighted test at $\lambda=0$ and height $M'$ has $J(0)<0$ and
$$
  \int_0^{M'}J(s)\,ds
     \le -(M')^2/2+1+M'\log 2+\pi^2/6<0
$$
by the same bounds on the two logs. Both signs persist by continuity of the expressions in Section 2, using local integrability of $l$ at zero after reversing the variable in its integral.

For every continuous fixed profile in this height range at $\mu\le1/9$, the ratio $g(x)/(\pi^2-x^2)$ extends continuously to the endpoints with positive value $1/(2\pi)$ by Theorem 2. Hence it attains a finite maximum and a strictly positive minimum. Take $D$ in Section 4 at least one and $d<1/(2\pi)$, reducing $d$ if necessary. If the maximum were larger than $D$, applying [1, Proposition 3.2] with the maximum itself as upper barrier coefficient gives an impossible interior contact. Now if the minimum were below $d$, apply [1, Proposition 3.3] with that smaller coefficient at the interior minimum. Thus every such profile belongs to the same $W$ and gives a member of the compact set $Z$ of Section 4. This proves subsequential convergence. Monotonicity gives a unique pointwise limit and hence uniform convergence by compactness.

# References

1. D. Huang, J. Tong and X. Zheng, [Uniformly Rotating Vortex Patches with 90-Degree Corners](https://arxiv.org/abs/2608.13134v2), especially Sections 2–5, Remark 5.8 and Appendix C.
2. Y. Wang, G. Zhang and M. Zhou, [Boundary regularity of uniformly rotating vortex patches and an unstable elliptic free boundary problem](https://doi.org/10.4171/AIHPC/183), *Ann. Inst. H. Poincaré C Anal. Non Linéaire* **43** (2026), 759–785, especially Section 3 and the cone calculation at (3.6).
