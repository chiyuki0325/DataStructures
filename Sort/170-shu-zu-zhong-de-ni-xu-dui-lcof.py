from typing import List


class Solution:
    def reversePairs(self, record: List[int]) -> int:
        reversed_pairs = 0

        def merge_sort(arr: List[int]) -> List[int]:
            if len(arr) <= 1:
                return arr

            n = len(arr)//2
            l = merge_sort(arr[:n])
            r = merge_sort(arr[n:])

            return merge(l, r)

        def merge(arr1: List[int], arr2: List[int]) -> List[int]:
            nonlocal reversed_pairs
            # 合并两个有序数组
            target = []
            i = 0
            j = 0
            m = len(arr1)
            n = len(arr2)
            while i < m and j < n:
                if arr1[i] > arr2[j]:
                    # print(arr1[i:], arr2[j])
                    reversed_pairs += (m-i)
                    target.append(arr2[j])
                    j += 1
                else:
                    target.append(arr1[i])
                    i += 1
            target.extend(arr1[i:])
            target.extend(arr2[j:])
            return target

        # print(merge_sort(record))
        # print(reversed_pairs)
        merge_sort(record)
        return reversed_pairs


if __name__ == "__main__":
    s = Solution()
    assert s.reversePairs([5, 3, 2, 4, 1]) == 8
    assert s.reversePairs([9, 7, 5, 4, 6]) == 8
