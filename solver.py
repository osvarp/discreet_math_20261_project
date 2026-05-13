"""
Author: You
"""
import structure
class PoliticalSAT(structure.VirtualPoliticalSAT):
	def __init__(self,seats:list[int],policies:list[list[int]]):
		self.seats=seats
		self.policies=policies
	def solve_stability(self,percentage:float)->list[int]:
		## NOTES: my code in 'main.py' depends on you outputing 
		##         all elements as 0 in case the assignation is impossible
		n:int=len(self.seats) # base stuff
		p:int=len(self.policies[0])

		## do stuff 

		return [0 for _ in range(p)]
	def generate_dnf(self)->str:
		n:int=len(self.seats) # base stuff
		p:int=len(self.policies[0])

		## do stuff 

		return "-_-"
