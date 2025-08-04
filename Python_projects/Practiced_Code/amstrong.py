num=int(input("Enter a number:"))
original_num=num
power=len(str(num))
amstrong_sum=0
while num>0:
	digit=num%10
	amstrong_sum+=digit**power
	num=10
	if amstrong_sum==original_num:
		print("amstrong number")
	else:
		print("not amstrong number")
