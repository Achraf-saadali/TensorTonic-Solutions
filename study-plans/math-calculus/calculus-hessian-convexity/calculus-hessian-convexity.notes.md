# **Hessian Matrix &amp; Convexity of Linear Regression Loss**
## **From Gradients to Second Derivatives**

In single-variable calculus, the first derivative f′(x)_f_′(_x_) gives the slope of a function, and the second derivative f′′(x)_f_′′(_x_) gives the curvature - how the slope itself changes. A function is convex (bowl-shaped) when f′′(x)≥0_f_′′(_x_)≥0 everywhere, and strictly convex when f′′(x)&gt;0_f_′′(_x_)&gt;0 everywhere.

For a multivariate function L:Rd→R_L_:R_d_→R, the natural generalization of the second derivative is the **Hessian matrix** H∈Rd×d**H**∈R_d_×_d_:

H=∇2L=(∂2L∂w12∂2L∂w1∂w2⋯∂2L∂w1∂wd∂2L∂w2∂w1∂2L∂w22⋯∂2L∂w2∂wd⋮⋮⋱⋮∂2L∂wd∂w1∂2L∂wd∂w2⋯∂2L∂wd2)**H**=∇2_L_=​∂_w_12​∂2_L_​∂_w_2​∂_w_1​∂2_L_​⋮∂_wd_​∂_w_1​∂2_L_​​∂_w_1​∂_w_2​∂2_L_​∂_w_22​∂2_L_​⋮∂_wd_​∂_w_2​∂2_L_​​⋯⋯⋱⋯​∂_w_1​∂_wd_​∂2_L_​∂_w_2​∂_wd_​∂2_L_​⋮∂_wd_2​∂2_L_​​​

Each entry Hij=∂2L∂wi∂wj_Hij_​=∂_wi_​∂_wj_​∂2_L_​ measures how the partial derivative with respect to wi_wi_​ changes when wj_wj_​ is varied. For smooth functions, the mixed partial derivatives commute: ∂2L∂wi∂wj=∂2L∂wj∂wi∂_wi_​∂_wj_​∂2_L_​=∂_wj_​∂_wi_​∂2_L_​, so the Hessian is always a symmetric matrix.
### **The Hessian and Curvature**

The Hessian encodes the curvature of L_L_ in all directions. The second-order Taylor expansion of L_L_ around a point w**w** is:

L(w+δ)≈L(w)+∇L(w)⊤δ+12δ⊤Hδ_L_(**w**+***δ***)​≈_L_(**w**)+∇_L_(**w**)⊤***δ***+21​***δ***⊤**H*****δ***​

The quadratic term 12δ⊤Hδ21​***δ***⊤**H*****δ*** determines whether the function curves upward (positive curvature, like a bowl) or downward (negative curvature, like a dome) in the direction δ***δ***.
## **The Hessian of Linear Regression Loss**

Recall the sum-of-squared-errors loss for linear regression:

L(w)=∥y−Xw∥2=(y−Xw)⊤(y−Xw)_L_(**w**)=∥**y**−**Xw**∥2=(**y**−**Xw**)⊤(**y**−**Xw**)

We derived the gradient in the previous problem:

∇L(w)=−2X⊤(y−Xw)=2X⊤Xw−2X⊤y∇_L_(**w**)=−2**X**⊤(**y**−**Xw**)=2**X**⊤**Xw**−2**X**⊤**y**

The Hessian is obtained by differentiating the gradient:

H=∂∂w(∇L)=∂∂w(2X⊤Xw−2X⊤y)**H**​=∂**w**∂​(∇_L_)=∂**w**∂​(2**X**⊤**Xw**−2**X**⊤**y**)​

Since 2X⊤y2**X**⊤**y** is a constant (with respect to w**w**) and ∂∂w(Aw)=A∂**w**∂​(**Aw**)=**A** for a constant matrix A**A**:

H=2X⊤X**H**=2**X**⊤**X**​

This is a remarkably clean result: the Hessian of the SSE loss depends only on the data matrix X**X**, not on the targets y**y** or the current weights w**w**. The Hessian is constant everywhere - the curvature of the loss surface is the same at every point in weight space. This is a defining property of quadratic functions.
### **Component-wise Derivation**

To verify, let us compute Hjk_Hjk_​ directly:

∂L∂wj=−2∑i=1nxij(yi−∑ℓwℓxiℓ)∂_wj_​∂_L_​=−2∑_i_=1_n_​_xij_​(_yi_​−∑ℓ​_w_ℓ​_xi_ℓ​)

Hjk=∂2L∂wj∂wk=−2∑i=1nxij⋅∂∂wk(yi−∑ℓwℓxiℓ)=−2∑i=1nxij(−xik)=2∑i=1nxijxik_Hjk_​​=∂_wj_​∂_wk_​∂2_L_​=−2_i_=1∑_n_​_xij_​⋅∂_wk_​∂​(_yi_​−ℓ∑​_w_ℓ​_xi_ℓ​)=−2_i_=1∑_n_​_xij_​(−_xik_​)=2_i_=1∑_n_​_xij_​_xik_​​

In matrix notation, Hjk=2(X⊤X)jk_Hjk_​=2(**X**⊤**X**)_jk_​, confirming H=2X⊤X**H**=2**X**⊤**X**.
## **Positive Semi-Definiteness and Convexity**
### **Definition of Positive Semi-Definiteness**

A symmetric matrix A∈Rd×d**A**∈R_d_×_d_ is **positive semi-definite (PSD)** if:

v⊤Av≥0for all v∈Rd**v**⊤**Av**≥0for all **v**∈R_d_

It is **positive definite (PD)** if the inequality is strict for all v≠0**v**=**0**:

v⊤Av&gt;0for all v≠0**v**⊤**Av**&gt;0for all **v**=**0**
### **Eigenvalue Characterization**

For a symmetric matrix, PSD and PD are equivalent to conditions on the eigenvalues:

- **PSD**   ⟺  ⟺ all eigenvalues λi≥0_λi_​≥0
- **PD**   ⟺  ⟺ all eigenvalues λi&gt;0_λi_​&gt;0

This follows from the spectral decomposition: A=QΛQ⊤**A**=**QΛQ**⊤ where Q**Q** is orthogonal and Λ**Λ** is diagonal with eigenvalues. Then:

v⊤Av=v⊤QΛQ⊤v=u⊤Λu=∑i=1dλiui2**v**⊤**Av**​=**v**⊤**QΛQ**⊤**v**=**u**⊤**Λu**=_i_=1∑_d_​_λi_​_ui_2​​

where u=Q⊤v**u**=**Q**⊤**v**. Since ui2≥0_ui_2​≥0 for all i_i_, the entire sum is non-negative if and only if all λi≥0_λi_​≥0.
### **Convexity Theorem**

**Theorem**: A twice-differentiable function L:Rd→R_L_:R_d_→R is convex if and only if its Hessian H(w)**H**(**w**) is positive semi-definite for all w**w**.

**Corollary**: If H(w)**H**(**w**) is positive definite for all w**w**, then L_L_ is strictly convex, meaning it has at most one global minimum and no local minima.
### **Proving Convexity of the SSE Loss**

For the SSE loss, the Hessian is H=2X⊤X**H**=2**X**⊤**X**. We need to show this is PSD.

For any vector v∈Rd**v**∈R_d_:

v⊤Hv=2v⊤X⊤Xv=2(Xv)⊤(Xv)=2∥Xv∥2≥0**v**⊤**Hv**​=2**v**⊤**X**⊤**Xv**=2(**Xv**)⊤(**Xv**)=2∥**Xv**∥2≥0​

Since the squared norm is always non-negative, H**H** is PSD, and therefore the SSE loss is convex. This is a fundamental result: **linear regression with squared error loss is always a convex optimization problem**.
### **When is the Loss Strictly Convex?**

The Hessian 2X⊤X2**X**⊤**X** is PD (strictly convex) if and only if Xv≠0**Xv**=**0** for all v≠0**v**=**0**, which means X**X** has full column rank (rank(X)=drank(**X**)=_d_). This requires n≥d_n_≥_d_ (at least as many samples as features) and that the columns of X**X** are linearly independent.

When X**X** is rank-deficient (e.g., when features are collinear or n&lt;d_n_&lt;_d_), some eigenvalues of X⊤X**X**⊤**X** are zero, the loss is convex but not strictly convex, and the minimum is not unique - there is a subspace of equally optimal solutions.
## **Eigenvalues and the Loss Landscape**

The eigenvalues of the Hessian H=2X⊤X**H**=2**X**⊤**X** have direct geometric and computational significance.
### **Geometric Interpretation**

The eigenvectors of H**H** define the **principal axes** of the loss surface's curvature. The corresponding eigenvalues λ1≤λ2≤⋯≤λd_λ_1​≤_λ_2​≤⋯≤_λd_​ give the curvature along each axis:

- **Large eigenvalue**: high curvature, the loss changes rapidly in this direction. Moving a small distance along this eigenvector produces a large change in loss.
- **Small eigenvalue**: low curvature, the loss changes slowly. The loss is nearly flat in this direction.
- **Zero eigenvalue**: zero curvature, the loss is perfectly flat. Moving along this eigenvector does not change the loss at all (the minimum is degenerate along this direction).
### **The Condition Number**

The condition number κ_κ_ of the Hessian is the ratio of the largest to the smallest positive eigenvalue:

κ=λmax⁡λmin⁡_κ_=_λ_min​_λ_max​​

The condition number measures how elongated the level curves of the loss function are:

- κ=1_κ_=1: the level curves are circles (or hyperspheres in higher dimensions). The loss surface is equally curved in all directions, and gradient descent converges in one step with the optimal learning rate.
- κ≫1_κ_≫1: the level curves are highly elongated ellipses. Gradient descent zigzags along the narrow direction and converges slowly. The convergence rate is proportional to (κ−1)/(κ+1)(_κ_−1)/(_κ_+1).

In practice, ill-conditioned problems (large κ_κ_) are common when features have very different scales (e.g., one feature ranges from 0 to 1 and another from 0 to 10000). Feature normalization reduces κ_κ_ and speeds up training.
## **Newton's Method and the Hessian Inverse**

Newton's method uses the Hessian to account for curvature when choosing the update direction:

wt+1=wt−H−1∇L(wt)**w**_t_+1​=**w**_t_​−**H**−1∇_L_(**w**_t_​)

For the SSE loss:

wt+1=wt−(2X⊤X)−1⋅2(X⊤Xwt−X⊤y)**w**_t_+1​=**w**_t_​−(2**X**⊤**X**)−1⋅2(**X**⊤**Xw**_t_​−**X**⊤**y**)

=wt−wt+(X⊤X)−1X⊤y=(X⊤X)−1X⊤y=**w**_t_​−**w**_t_​+(**X**⊤**X**)−1**X**⊤**y**=(**X**⊤**X**)−1**X**⊤**y**

Newton's method reaches the exact optimum in a single step for quadratic losses. This is because the quadratic Taylor approximation is exact, so the Newton step perfectly accounts for the loss surface geometry.

For non-quadratic losses (logistic regression, neural networks), the Hessian varies with w**w**, and Newton's method requires multiple iterations. But each iteration uses curvature information to take better steps than gradient descent.
### **Comparison: Gradient Descent vs Newton's Method**

**PropertyGradient DescentNewton's Method**Update−α∇L−_α_∇_L_−H−1∇L−**H**−1∇_L_Per-step costO(nd)_O_(_nd_)O(nd+d3)_O_(_nd_+_d_3)Steps to convergeO(κlog⁡(1/ϵ))_O_(_κ_log(1/_ϵ_))O(log⁡log⁡(1/ϵ))_O_(loglog(1/_ϵ_))HyperparametersLearning rate α_α_None

Newton's method converges quadratically (doubling digits of accuracy per step) compared to gradient descent's linear convergence. However, it requires computing and inverting the d×d_d_×_d_ Hessian, which costs O(d3)_O_(_d_3) per step. For large d_d_, this is prohibitive, motivating quasi-Newton methods (like L-BFGS) that approximate the Hessian inverse.
## **The Structure of X⊤XX⊤X**

The Gram matrix G=X⊤X**G**=**X**⊤**X** has entries:

Gjk=∑i=1nxijxik=x:,j⊤x:,k_Gjk_​=∑_i_=1_n_​_xij_​_xik_​=**x**:,_j_⊤​**x**:,_k_​

where x:,j**x**:,_j_​ is the j_j_-th column (feature) of X**X**. Each entry is the dot product of two feature columns.

- **Diagonal entries** Gjj=∥x:,j∥2_Gjj_​=∥**x**:,_j_​∥2: the squared norm of feature j_j_. Features with large magnitudes produce large diagonal entries.
- **Off-diagonal entries** Gjk_Gjk_​: the inner product between features j_j_ and k_k_. If features are orthogonal, Gjk=0_Gjk_​=0. If features are correlated, ∣Gjk∣∣_Gjk_​∣ is large.

When the features are orthonormal (X⊤X=I**X**⊤**X**=**I**), the Hessian is 2I2**I**, all eigenvalues are 2, κ=1_κ_=1, and the loss surface is perfectly isotropic. This is the ideal case for optimization.

When features are collinear (e.g., feature 2 = 2 times feature 1), X⊤X**X**⊤**X** becomes singular (rank-deficient), one eigenvalue is zero, and there are infinitely many optimal weight vectors.
## **Connection to Regularization**

When X**X** is rank-deficient or ill-conditioned, L2 regularization (ridge regression) modifies the loss:

Lridge(w)=∥y−Xw∥2+λ∥w∥2_L_ridge​(**w**)=∥**y**−**Xw**∥2+_λ_∥**w**∥2

The Hessian becomes:

Hridge=2X⊤X+2λI**H**ridge​=2**X**⊤**X**+2_λ_**I**

Adding 2λI2_λ_**I** shifts all eigenvalues by 2λ2_λ_: if μi_μi_​ are the eigenvalues of 2X⊤X2**X**⊤**X**, the regularized eigenvalues are μi+2λ_μi_​+2_λ_. Since λ&gt;0_λ_&gt;0, all regularized eigenvalues are strictly positive, making Hridge**H**ridge​ positive definite and the regularized loss strictly convex.

The condition number also improves:

κridge=μmax⁡+2λμmin⁡+2λ≤μmax⁡μmin⁡=κ_κ_ridge​=_μ_min​+2_λμ_max​+2_λ_​≤_μ_min​_μ_max​​=_κ_

Regularization simultaneously makes the problem well-posed (unique solution) and better-conditioned (easier to optimize). This dual benefit explains why regularization is so ubiquitous in machine learning.
## **Computing Eigenvalues in Practice**

For a symmetric matrix, eigenvalues can be computed using several methods:

**Characteristic polynomial**: Solve det⁡(A−λI)=0det(**A**−_λ_**I**)=0. For 2×22×2 matrices, this is a quadratic equation. For larger matrices, this approach is numerically unstable and rarely used in practice.

**QR algorithm**: The standard method used by numpy's `np.linalg.eigvalsh`. It iteratively applies QR decomposition to converge to the eigenvalues. For a d×d_d_×_d_ matrix, this takes O(d3)_O_(_d_3) time.

**Power iteration**: Finds the largest eigenvalue by repeatedly multiplying by the matrix. Useful for sparse or very large matrices where only a few eigenvalues are needed.

For our problem, we use `np.linalg.eigvalsh`, which is specialized for symmetric (Hermitian) matrices and guarantees real eigenvalues returned in ascending order. This is more numerically stable than the general `np.linalg.eigvals` for symmetric matrices.
## **The Hessian in Neural Networks**

For neural networks with nonlinear activations, the Hessian is no longer constant - it depends on both the data and the current weights. This has profound consequences:

1. **The loss is generally non-convex**: the Hessian has both positive and negative eigenvalues at some points, meaning the loss surface has saddle points and local minima.
2. **The Hessian changes during training**: as w**w** evolves, the curvature landscape shifts, making optimization more challenging than the fixed-curvature case of linear regression.
3. **Computing the full Hessian is prohibitive**: for a network with d_d_ parameters, the Hessian is d×d_d_×_d_. For modern networks with millions or billions of parameters, this is impossibly large.

Despite these challenges, the Hessian's eigenspectrum remains informative. Research has shown that the Hessian of trained neural networks often has a bulk of near-zero eigenvalues (corresponding to flat directions) and a few large positive eigenvalues (corresponding to a low-dimensional "important" subspace). This structure suggests that neural network loss landscapes, while non-convex, have special properties that make optimization tractable.
## **Summary of Key Relationships**

**PropertyConditionImplication**All eigenvalues ≥0≥0PSDConvex lossAll eigenvalues &gt;0&gt;0PDStrictly convex, unique minimumSome eigenvalue =0=0SingularFlat directions, non-unique minimumSome eigenvalue &lt;0&lt;0IndefiniteNon-convex, saddle points possibleκ_κ_ close to 1Well-conditionedGD converges quicklyκ≫1_κ_≫1Ill-conditionedGD converges slowly, zigzags

For linear regression with SSE loss, the Hessian 2X⊤X2**X**⊤**X** is always PSD (convex), PD when X**X** has full column rank, and the condition number depends on the feature scaling and correlations.
## **Geometric Interpretation: Elliptical Level Curves**

The second-order approximation of L_L_ near the minimum w∗**w**∗ (where ∇L=0∇_L_=0) is:

L(w)≈L(w∗)+12(w−w∗)⊤H(w−w∗)_L_(**w**)≈_L_(**w**∗)+21​(**w**−**w**∗)⊤**H**(**w**−**w**∗)

The level curves of this quadratic are ellipses (in 2D) or ellipsoids (in higher dimensions) defined by:

(w−w∗)⊤H(w−w∗)=c(**w**−**w**∗)⊤**H**(**w**−**w**∗)=_c_

The axes of these ellipses align with the eigenvectors of H**H**, and the lengths of the semi-axes are proportional to 1/λi1/_λi_​​. Large eigenvalues correspond to short axes (the loss rises steeply), and small eigenvalues correspond to long axes (the loss rises gently).

- For our quadratic SSE loss, this approximation is exact (not just approximate), so the level curves are always perfect ellipses whose shape is determined entirely by the eigenvalues of 2X⊤X2**X**⊤**X**.