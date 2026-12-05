def solution(A):
    # Sorting puts negatives on the left and positives on the right
    A.sort()

    left = 0
    right = len(A) - 1
    # -1 means "no answer yet" (a real absolute value is never negative)
    best = -1

    # "<=" instead of "<" because the problem allows P = Q (an element paired with itself)
    while left <= right:
        total = A[left] + A[right]

        # Absolute value by hand
        abs_total = total
        if abs_total < 0:
            abs_total = -abs_total

        # Keep the smallest one seen so far
        if best == -1 or abs_total < best:
            best = abs_total

        if total > 0:
            # Sum is too big: swap in a smaller number from the right side
            right = right - 1
        elif total < 0:
            # Sum is too small: swap in a bigger number from the left side
            left = left + 1
        else:
            # Sum is exactly 0, which is the smallest possible answer
            return 0

    return best