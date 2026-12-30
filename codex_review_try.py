"""codex 자동 리뷰를 확인하는 파일. merge 하지 않는다."""


def find(numbers, target):
    """오름차순 numbers 에서 target 의 자리를 찾는다. 없으면 -1"""
    low, high = 0, len(numbers) - 1
    while low <= high:
        mid = (low + high) // 2
        if numbers[mid] == target:
            return mid
        if numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
