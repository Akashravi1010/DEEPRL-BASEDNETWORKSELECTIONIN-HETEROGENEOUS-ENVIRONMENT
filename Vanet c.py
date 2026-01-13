
"""
GREY FIRE OPTIMAZATION(GWO ALGORITHM )
"""

#--------------------------------------------------------------------------------------------------------------------------------
"""IMPORTING THE LIBRARIES"""

import random as r
from multiprocessing import Pool
import math
from copy import deepcopy as dc
from finitefield import plot
import random
import sys
from finitefield import wsn

#--------------------------------------------------------------------------------------------------------------------------------
"""IMPORTING THE LIBRARIES"""

"""Common Function"""

def random_search(n,node_c):
    gens=[[0 for g in range(node_c)] for _ in range(n)]
    for i,gen in enumerate(gens) :
        r1=r.randint(1,node_c)
        for _r in range(r1):
            gen[_r]=1
        r.shuffle(gen)
    return gens

def exchange_binary(binary,score):
    al_binary=binary
    movement=math.tanh(score)
    if r.uniform(0,1) < movement:
        for i,b in enumerate(binary):
            al_binary[i]=case7(b)
    else:
        for i,b in enumerate(binary):
            al_binary[i]=case8(b)
    return al_binary

def case7(one_bin):
    return 1 if r.uniform(-0.1,0.9)<math.tanh(one_bin) else 0
def case8(one_bin):
    if r.uniform(-0.1,0.9)<math.tanh(int(one_bin)):
        if one_bin==1:
            return 0
        else:return 1
    else:return one_bin
def case9(one_bin,best):
    if r.uniform(0,1)<math.tanh(int(one_bin)):
        return best
    else:return 0

def GreyFire(Eval_Func,n=20,m_i=25,minf=0,node_c=1,prog=False,gamma=1.0,beta=0.20,alpha=0.25,mp=None):
    """
    input:{ Eval_Func: Evaluate_Function, type is class
            n: Number of wolf population, default=20
            m_i: Number of max iteration, default=300
            minf: minimazation flag, default=0, 0=maximization, 1=minimazation
    """
    estimate=0
    if node_c==None:
        node_c=Eval_Func().check_dimentions(node_c)
    #flag=dr
    global_best=float("-inf") if minf == 0 else float("inf")
    pb=float("-inf") if minf == 0 else float("inf")
    fit=[0 for i in range(n)]
    alter_gens=0
    global_position=tuple([0]*node_c)
    gen=tuple([0]*node_c)
    gens_dict = {tuple([0]*node_c):float("-inf") if minf == 0 else float("inf")}
    gens=random_search(n,node_c)
    if mp!=None:
        with Pool(mp) as p:
            alter_fit = p.map(estimate,[gens[i] for i in alter_gens])
        for i,j in zip(alter_fit,gens):
            gens_dict[tuple(j)]=i
            fit[i]=i
        global_best=max(fit)
        global_position=gens[fit.index(max(fit))]

    else:
        for gen in gens:
            if tuple(gen) in gens_dict:
                score = gens_dict[tuple(gen)]
            else:
                return gens 
                score=estimate(gen)
                gens_dict[tuple(gen)]=score
            if score > global_best:
                global_best=score
                global_position=dc(gen)
 
    miter=range(m_i)
    for it in miter:
        for i,x in enumerate(gens):
            if mp != None:
                for j,y in enumerate(gens):
                    if gens_dict[tuple(y)] < gens_dict[tuple(x)]:
                        gens[j]=exchange_binary(y,gens_dict[tuple(y)])
                    gen = gens[j]

                fit=[gens_dict[tuple(g)]  if tuple(g) in gens_dict  else(float("-inf") if minf == 0 else float("inf")) for g in gens]
                alter_gens=[i for i,g in enumerate(gens) if tuple(g) not in gens_dict]
                #print(len(alter_gens))
                with Pool(mp) as p:
                    alter_fit = p.map(estimate,[gens[i] for i in alter_gens])
                z=0
                for k in range(len(fit)):
                    if k in alter_gens:
                        fit[k]=alter_fit[z]
                        gens_dict[tuple(gens[k])]=alter_fit[z]
                    else:pass
                    if fit[k] > global_best if minf==0 else fit[k] < global_best:
                        global_best=dc(fit[k])
                        global_position=dc(gen)

            else:
                for j,y in enumerate(gens):
                    if gens_dict[tuple(y)] < gens_dict[tuple(x)]:
                        gens[j]=exchange_binary(y,gens_dict[tuple(y)])
                    gen = gens[j]
                    if tuple(gen) in gens_dict:
                        score = gens_dict[tuple(gen)]
                    else:
                        score=estimate(gens[j])
                        gens_dict[tuple(gen)]=score
                    if score > global_best if minf==0 else score < global_best:
                        global_best=dc(score)
                        global_position=dc(gen)
    print(len(gens_dict))
    return global_best,global_position,global_position.count(1)# -*- coding: utf-8 -*-


POPULATION_SIZE=50
light_intensity=[0,1]
firefly_size=50
light_absorbs=10
max_gen=20



class Individual(object):
	def __init__(self,chromosome):
		self.chromosome=chromosome
		self.fitness=self.calc_fitness()
	
	@classmethod
	def mutated_genes(self):
		return random.choice(light_intensity)
	
	def random_num():
		
		ones=random.randrange(5,10)
		zeros=100-ones
		Input = [zeros,ones] 
		Output = [] 

		# Number initialisation 
		no = 0

		# using iteration 
		for rep in Input: 
			for elem in range(rep): 
				Output.append(no) 
			no += 1

		# printing output 
		random.shuffle(Output)
		return Output
	
	@classmethod
	def create_li(self):

		chromosome=[]
		for _ in range(firefly_size):
			chromosome.append(self.mutated_genes())
#		
		return chromosome
			
	
	def mate (self,par2):

		child_chromosome=[]
		for gp1,gp2 in zip(self.chromosome,par2.chromosome):
			prob=random.random()


			if prob < 0.45:
				child_chromosome.append(gp1)
				
			elif prob < 0.9:
				child_chromosome.append(gp2)
			
			else:
				child_chromosome.append(self.mutated_genes())
				
		return Individual(child_chromosome)
	

	def calc_fitness(self):
		chrom=wsn.create_cluster(self.chromosome)
		self.chromosome=chrom
		
		fitness,chromosome=wsn.network_run(self.chromosome)
		return fitness
		
class Fitness():
    def main():
    	
    	generation=1
    	found=False
    	population=[]
    	wsn.initialize(firefly_size)
    	
    	for _ in range(POPULATION_SIZE):
    		li=Individual.create_li()
    		population.append(Individual(li))
    	best=population[0].chromosome
    	
    	
    	while not found:
    		global diff
    		
    		population=sorted(population,key=lambda x: x.fitness)
    		
    		if generation>max_gen and diff>=light_absorbs:
    			found=True
    			break
    		new_generation=[]

    		s=int((10*POPULATION_SIZE)/100)
    		new_generation.extend(population[:s])
    		
    		
    		s=int((90*POPULATION_SIZE)/100)
    		for _ in range(s):
    			parent1= random.choice(population[:50])
    			parent2=random.choice(population[:50])
    			child=parent1.mate(parent2)
    			new_generation.append(child)
    		
    		population=new_generation
    		
    		
    		
    		#print("Generation: {} \tChromosome: {} \tFitness:{}".format(generation,population[0].chromosome,population[0].fitness))
    		print("Generation: {} \tFitness:{}".format(generation,population[0].fitness))
    		print("No of CH",(population[0].chromosome).count(1))
    		generation+=1
    		
    		if generation>max_gen:
    			if population[0].chromosome==best:
    				diff+=1
    			else:
    				best=population[0].chromosome
    				diff=0
    		
    	#print("Generation: {} \tChromosome: {} \tFitness:{}".format(generation,population[0].chromosome,population[0].fitness))
    	print("Generation: {} \tFitness:{}".format(generation,population[0].fitness))
    	print("No of CH",(population[0].chromosome).count(1))
    	com_rounds = wsn.run(population[0].chromosome,(population[0].chromosome).count(1))
    	print("No of CH",(population[0].chromosome).count(1))
    	return com_rounds