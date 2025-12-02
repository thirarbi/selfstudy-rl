import time
nums1, m, nums2, n = [1,3,6,8,9,0,0,0,0], 5, [2,4,5,7], 4

def merge(nums1,m,nums2,n):

    i = m - 1
    j = n - 1
    k = m + n - 1
    step = 1
    while j >= 0:
        print(f'{nums1}' + '\n ' + '   '*i + 'i' + '   '*(k-i-1) + '  k' + '\n' + f'{nums2}' + '\n ' + '   '*j + 'j' + f'\n ============Step-{step}============')
        time.sleep(1)
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1

        else:
            nums1[k] = nums2[j]
            j -= 1
        k -= 1
        step += 1
    print(f'{nums1}' + '\n ' + '   '*i + 'i' + '   '*(k-i-1) + '  k' + '\n' + f'{nums2}' + '\n ' + '   '*j + 'j' + f'\n ============DONE!============')
    return 0

merge(nums1,m,nums2,n)