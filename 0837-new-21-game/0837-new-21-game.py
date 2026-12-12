class Solution(object):
    def new21Game(self, n, k, maxPts):
        if n < k:
            return 0.0
        if k == 0 or n >= k + maxPts - 1:
            return 1.0

        # Fast path: no state exits the window when k <= maxPts (O(1) space)
        if k <= maxPts:
            hi = maxPts if maxPts < n else n
            ans_num = float(hi - k + 1)
            window = 1.0
            for j in range(1, k):
                p = window / maxPts
                window += p
                hi = j + maxPts
                if hi > n:
                    hi = n
                ans_num += p * (hi - k + 1)
            return ans_num / maxPts

        # General path (guarantees k > maxPts >= 2): ring buffer of size maxPts
        exit_start = k - maxPts
        ring = [0.0] * maxPts
        ring[0] = 1.0
        window = 1.0
        ans_num = 0.0
        slot = 1

        for j in range(1, k):
            p = window / maxPts
            if j >= exit_start:
                hi = j + maxPts
                if hi > n:
                    hi = n
                ans_num += p * (hi - k + 1)

            # Combine comparable magnitudes before folding delta into window
            window += p - ring[slot]
            ring[slot] = p
            slot += 1
            if slot == maxPts:
                slot = 0
                # Re-anchor once per full lap to drop trapped rounding drift
                window = sum(ring)

        return ans_num / maxPts