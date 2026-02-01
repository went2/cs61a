
def square(x):
    return x * x

# ; 算 base 的 exp 次方，但用 log 复杂度
# ; eg. compute pow(2, 32) the logarithmic way
# ; logarithmic 跟二分法联系紧密
# ; pow(2,32)
# ; → square(pow(2,16))
# ; → square(square(pow(2,8)))
# ; → square(square(square(pow(2,4))))
# ; → square(square(square(square(pow(2,2)))))
# ; → square(square(square(square(square(pow(2,1)))))
# ; → base case
# ; if exp is even: base^exp = (base^(exp/2))^2
# ; if exp is odd: base^exp = base * base^(exp-1)
def pow(base, exp):
    """compute pow(base, exp) the logarithmic way.
    if exp is even: base^exp = (base^(exp/2))^2
    if exp is odd: base^exp = base * base^(exp-1)
    """
    if exp == 0:
        return 1
    if exp % 2 == 0:
        return square(pow(base, exp/2))
    if exp % 2 != 0:
        # 这里不能写 base * pow(base, exp-1)
        # 而要将 exp-1 套用到上面的流程
        # 这样才能将调用过程减半
        return base * square(pow(base, (exp-1)/2))