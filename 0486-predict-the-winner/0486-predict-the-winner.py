class Solution:
    def predictTheWinner(self, nums: list[int]) -> bool:
        def solve(left, right, p1, p2, turn):

            if left > right:
                return p1 >= p2

            if turn == 0:
                return (
                    solve(left + 1, right, p1 + nums[left], p2, 1)
                    or
                    solve(left, right - 1, p1 + nums[right], p2, 1)
                )
            else:
                return (
                    solve(left + 1, right, p1, p2 + nums[left], 0)
                    and
                    solve(left, right - 1, p1, p2 + nums[right], 0)
                )

        return solve(0, len(nums) - 1, 0, 0, 0)