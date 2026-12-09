class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pomocniNiz1 = []
        pomocniNiz2 = [1] * len(nums)
        novaLista = [1] * len(nums)
        prod = 1
        for i in range(len(nums)):
            prod = prod * nums[i]
            pomocniNiz1.append(prod)
        prod = 1
        for i in range(len(nums) -1 , -1 , -1):
            prod = prod * nums[i]
            pomocniNiz2[i] = prod
        
        for i in range(len(nums)):
            if i == 0:
                novaLista[i] = pomocniNiz2[i+1]
            elif i == (len(nums) - 1):
                novaLista[i] = pomocniNiz1[i-1]
            else:
                novaLista[i] = (pomocniNiz1[i-1] * pomocniNiz2[i+1])
        
        return novaLista

