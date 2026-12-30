class Solution(object):
    r=[]
    def convertTemperature(self, celsius):
        k=celsius+273.15
        f=celsius*1.80+32.00
        r=[k,f]
        return r
