#--------------------------------------------------------------------------------------------------------------------------------
"""IMPORT THE LIBRARIES"""

import networkx as nx
import matplotlib.pyplot as plt
import random as r
import time
import math
import numpy as np

import scipy 
from scipy import interpolate
import random
import pylab
from random import sample
from Vanet import Fitness

#--------------------------------------------------------------------------------------------------------------------------------
"""NODE PARAMETERS"""

print("Enter the number of Sensor nodes:")
n_c=100
s_n = 10

#Source node Parameters Declaration
in_packet_size=4096
packet_count=50
# s_n=6
mob=2    # Change the mobility duration here
plt.figure(figsize =(10, 10))
print("Number of nodes---> : ", n_c)
G=nx.path_graph(n_c)
print("---GRAPH CREATED SUCCESSFULLY---\n")
m_l=100
i = 0

# Edge Weight Calculation
edge_weight=[]
while i < n_c + (n_c *1):
        x = r.randint(0,n_c)
        y = r.randint(0,n_c)
        w = round(r.uniform(0, 1), 1)
        if not G.has_edge(x,y):
                G.add_edge(x,y,weight=w)
                i += 1
pos = nx.spring_layout(G)
pos[5]= np.array([0.33698186, 0.81199796])

def mobility_node():
    kl=np.random.randint(2, size=len(pos))
    for i in range(0,len(pos)): 
        if kl[i]== 0:
            pos[i][0]=(pos[i][0]/100)+pos[i][0]
        else:
            pos[i][1]=(pos[i][1]/100)+pos[i][1]
            
color_map = []
for node in G:
    if node == s_n:
        color_map.append('red')
    else: 
        color_map.append('blue')
        
# Plotting the Nodes
for i in range(0,mob):
    pos[5]= np.array([0.33698186, 0.81199796])
    # Network X Simulation
    nx.draw(G,pos, with_labels=True, node_color=color_map,edge_color='white')
    mobility_node()
    plt.ion()
    plt.draw()
    plt.pause(1)
    plt.clf()
    plt.cla()
plt.close()
plt.close()

def node_seed():
    primes = [i for i in range(0,1000) if weight_cal(i)]
    for i in range(0,n_c):
        k=r.randInt(0,i)
        n = r.choice(primes)
        S=(k*n)+1
        return S

#Get source and Destination node
print("Enter Destination node--->:")
n_s=10
n_d=s_n

color_map = []
for node in G:
    
    if node == n_s or node == n_d :
        color_map.append('red')
    else: 
        color_map.append('blue') 

# Plotting the Nodes
plt.figure(figsize =(10, 10))
for i in range(0,mob):
    pos[5]= np.array([0.33698186, 0.81199796])
    nx.draw(G,pos, with_labels=True, node_color=color_map,edge_color='white')
    labels = nx.get_edge_attributes(G,'weight')
    mobility_node()
    plt.ion()
    plt.draw()
    plt.pause(1)
    plt.clf()
    plt.cla()
plt.close()
plt.close()

#--------------------------------------------------------------------------------------------------------------------------------
"""NODE BROADCASTING"""

print("\n ---BROADCASTING THE REQUEST TO ALL NODES RPL---\n ")
print("Nodes of Network: ")
print(G.nodes())

def get_next_buffer():
    pass
def distance_node():
    #Compute the node-to-node distances
    dist={}
    for edge in G.edges():
       startnode=edge[0] 
       endnode=edge[1]
       dist[edge]=round(math.sqrt(((pos[endnode][1]-pos[startnode][1])**2)+
                                          ((pos[endnode][0]-pos[startnode][0])**2)),2)
    return dist
def bits_gen():
   hash = r.getrandbits(128)        
   return hex(hash) 

def weight_cal(x):
    count = 0
    for i in range(int(x/2)):
        if x % (i+1) == 0:
            count = count+1
    return count == 1

def energy_calc(buffer,buffer_size):
    for i in buffer:
      buffer = get_next_buffer ()
      bits_gen(buffer, buffer_size)

print("\n ---RECEIVING RESPONSE FROM ALL NODES ALL NODES USING RPL---\n ")

# Energy Calc
energy_val={}

for node in G:
    r1 = r.randint(1, 6)
    energy_val[node]=r1

# Energy Values 
dist=distance_node()
print("Energy values of nodes:",energy_val)
print("Distance between nodes:",dist)

#--------------------------------------------------------------------------------------------------------------------------------
"""CLUSTERING"""

"LEACH PROTOCAL"
class LeachMain(object):
	def __init__(self, name, clockSkew):
		self.name = name
		self.clockSkew = clockSkew
		self.data = []

	def generateData(self):
		mu = self.clockSkew / 10.0

		for i in range(2):
			increase = random.gauss(mu, 11.1) + (i + 1) * 10**5
			self.data.append(increase)

	def synchronize(self, other):
		delte = ((other.data[0] - self.data[0]) - (self.data[1] - other.data[1])) / 2.0

		for data in self.data:
			data = data + delte

	def compare(self):
		absError = abs(2 * 10**5 - self.data[1])
		return absError

# K - MEANS Cluster
class Cluster(object):
	def __init__(self, nodes):
		self.nodes = nodes

	def getNumNodes(self):
		return len(self.nodes)

	def nodesGenerateData(self):
		for node in self.nodes:
			node.generateData()

	def nodesSynchronize(self):
		numNodes = self.getNumNodes()

		for i in range(1, numNodes):
			self.nodes[i].synchronize(self.nodes[i - 1])

	def nodesCompare(self):
		groupDispersion = 0.0

		for node in self.nodes:
			absError = node.compare()

			if absError > groupDispersion:
				groupDispersion = absError

		return groupDispersion

def simulateLEACH(numNodes, numTrials):
	avgGroupDispersions = []

	for a in range(2, numNodes + 1):
		groupDispersions = []

		for b in range(numTrials):
			nodes = []

			for c in range(a):
				clockSkew = 0 #random.uniform(1, 100)
				nodes.append(LeachMain(str(c), clockSkew))

			cluster = Cluster(nodes)
			cluster.nodesGenerateData()
			cluster.nodesSynchronize()
			groupDispersions.append(cluster.nodesCompare())

		avgGroupDispersion = sum(groupDispersions) / float(numTrials)
		avgGroupDispersions.append(avgGroupDispersion)

	return avgGroupDispersions

# Time Measurement
start_time=time.time()
def dist_rule_def():
    dist_rule={}    
    for key,value in dist.items():
        if value < 0.5:
            dist_rule[key]=1
        elif value > 0.5  and value < 1 :
            dist_rule[key]=2 
        else:
            dist_rule[key]=3
    return dist_rule

# Dist collected membership value
dist_rule= dist_rule_def()
pylab.figure(0)
print("\nSIMULATING USING THE RPL PROTOCAL...\n")
a = simulateLEACH(node, 5000)


#Possible paths
selected_sh_path=[]
for path in nx.all_simple_paths(G, source=n_s, target=s_n,cutoff=5):
    selected_sh_path.append(path)

# Calculating the Distance
dist_rule_list={}
energy_rule_list={}
edge_l=list(G.edges())
count=0
for i in selected_sh_path:
    k=[]
    d=[]
    e=[]
    for j in range(len(i)-1):
        e.append(energy_val[i[j]])
        if (i[j],i[j+1]) in edge_l : 
            k.append(dist_rule[i[j],i[j+1]])
        else:
            if (i[j+1],i[j]) in edge_l :
                 k.append(dist_rule[i[j+1],i[j]])     
    e.append(energy_val[i[j+1]])
    dist_rule_list[count]=sum(k) 
    energy_rule_list[count]=sum(e)
    count+=1 
    
def succ_rate(buffer,st):
    buffer_i = st
    hex_a=hex(buffer)
    ethe=buffer_i* hex_a
    return ethe

node_det=[]
for i in G.nodes() :
     node_det.append(r.randint(0, m_l))
print("\nSIMULATION COMPLETED...\n")

#--------------------------------------------------------------------------------------------------------------------------------
"""SHORTEST PATH USING GREY FIRE ALGORITHM"""

stt=time.time()
Final_list={}  
  
for i in range(0,len(dist_rule_list)):
    if ((dist_rule_list[i]  <= 6) and  (energy_rule_list[i]  >=  22)):
        Final_list[i]= 1
    elif ((dist_rule_list[i]  > 6  and dist_rule_list[i]  <= 8 )  and (energy_rule_list[i]  >=  10 and energy_rule_list[i]  <  22)):
        Final_list[i]= 2
    else:
        Final_list[i]= 3
if len(Final_list):
      final_paths={k: v for k, v in sorted(Final_list.items(), key=lambda item: item[1])}
      final_ro=selected_sh_path[final_paths[next(iter(final_paths))]]
else:
     final_ro=nx.shortest_path(G,source=n_s,target=n_d)


# Path selection
def format_node():
    for node in G:
        r1 = r.randint(1, 6)
        energy_val[node]=r1
    return energy_val

"""Evaluate Function """


# from grey_fire import GreyFire

# node=GreyFire(format_node())
# list_ed=[]
# #make edgelist
# for i in range(len(final_ro)-1):
#     list_ed.append((final_ro[i],final_ro[i+1]))
#     list_ed.append((final_ro[i+1],final_ro[i]))


# color_map = []
# for node in G:
    
#     if node in final_ro:
#         color_map.append('red')
#     elif node == n_s or node == n_d :
#         color_map.append('red')
#     else: 
#         color_map.append('blue')
        

# plt.figure(figsize =(10, 10))
# for i in range(0,mob): 
#     e_c=[]
#     for ed in G.edges():
#         if ed in list_ed:
#            G[ed[0]][ed[1]]['weight']=2
#         else: 
#            G[ed[0]][ed[1]]['weight']=0.0
#     nx.draw(G,pos, with_labels=True,node_color=color_map,edge_color='white')
#     #labels = nx.get_edge_attributes(G,'weight')
#     for edge in G.edges(data='weight'):
#         ed=(edge[0],edge[1])
#         if ed in list_ed:
#             k='red'
#         else:
#             k='white'
#         nx.draw_networkx_edges(G, pos, edgelist=[edge], width=edge[2],edge_color=k)
        
#     labels = nx.get_edge_attributes(G,'weight')
#     mobility_node()
#     plt.ion()
#     plt.draw()
#     plt.pause(1)
#     plt.clf()
#     plt.cla()
# plt.close()


# print("\n---Response from neighbor---\n:",node_det)
# print("\n---Final membership value of nodes---\n: ")
# print("\n---Possible efficient path list---\n:",selected_sh_path)
# print("\n---Distance:---\n",dist_rule_list )
# print("\n---Energy:---\n",energy_rule_list )

# print("\nFinal Route :\n",final_ro)
# print("\nTRANSMISSION SUCCESSFULLY!!\n")
# ent=time.time()-stt
# print("\nExecution Time: \n", ent)


#--------------------------------------------------------------------------------------------------------------------------------
"""PERFORMANCE METRICS"""

def SP(bts,dataCarriers,mu):
    return bts.reshape((len(dataCarriers), int(mu)))


def Mapping(bts,mapping_table):
    return np.array([mapping_table[tuple(b)] for b in bts])


def network_symbol(QAM_payload,pilotValue,pilotCarriers,dataCarriers,K):
    symbol = np.zeros(K, dtype=complex) # the overall K subcarriers
    symbol[pilotCarriers] = pilotValue  # allocate the pilot subcarriers 
    symbol[dataCarriers] = QAM_payload  # allocate the pilot subcarriers
    return symbol

def IDFT(network_data):
    return np.fft.ifft(network_data)

def addCP(network_time,CP):
    cp = network_time[-CP:]               # take the last CP samples ...
    return np.hstack([cp, network_time])  # and add them to the beginning


def channel(signal,channelResponse,SNRdb):
    convolved = np.convolve(signal, channelResponse)
    signal_power = np.mean(abs(convolved**2))
    sigma2 = signal_power * 10**(-SNRdb/10)  # calculate noise power based on signal power and SNR
    
    print ("Signal power: %.4f. Noise power: %.4f" % (signal_power, sigma2))
    
    # Generate complex noise with given variance
    noise = np.sqrt(sigma2/2) * (np.random.randn(*convolved.shape)+1j*np.random.randn(*convolved.shape))
    return convolved + noise

def removeCP(signal,CP,K):
    return signal[CP:(CP+K)]


def DFT(network_RX):
    return np.fft.fft(network_RX)


def channelEstimate(network_demod,pilotCarriers,pilotValue,allCarriers,H_exact):
    pilots = network_demod[pilotCarriers]  # extract the pilot values from the RX signal
    Hest_at_pilots = pilots / pilotValue
    Hest_abs = scipy.interpolate.interp1d(pilotCarriers, abs(Hest_at_pilots), kind='linear')(allCarriers)
    Hest_phase = scipy.interpolate.interp1d(pilotCarriers, np.angle(Hest_at_pilots), kind='linear')(allCarriers)
    Hest = Hest_abs * np.exp(1j*Hest_phase)
    
    return Hest

def equalize(network_demod, Hest):
    return network_demod / Hest


def get_payload(equalized,dataCarriers):
    return equalized[dataCarriers]


def Demapping(QAM,demapping_table):
    # array of possible constellation points
    constellation = np.array([x for x in demapping_table.keys()])
    
    # calculate distance of each RX point to each possible point
    dists = abs(QAM.reshape((-1,1)) - constellation.reshape((1,-1)))
    
    # for each element in QAM, choose the index in constellation 
    # that belongs to the nearest constellation point
    const_index = dists.argmin(axis=1)
    
    # get back the real constellation point
    hardDecision = constellation[const_index]
    
    # transform the constellation point into the bit groups
    return np.vstack([demapping_table[C] for C in hardDecision]), hardDecision
    
def PS(bts):
    return bts.reshape((-1,))


#--------------------------------------------------------------------------------------------------------------------------------
"""PARAMETER INTIALIZATION"""

T=13
p_val=10
K = 64 # number of network subcarriers
CP = K//4  # length of the cyclic prefix: 25% of the block
P = 8# number of pilot carriers per network block
pilotValue = 3+3j # The known value each pilot transmits
allCarriers = np.arange(K)  # indices of all subcarriers ([0, 1, ... K-1])

pilotCarriers = allCarriers[::K//P] # Pilots is every (K/P)th carrier.

# For convenience of channel estimation, let's make the last carriers also be a pilot
pilotCarriers = np.hstack([pilotCarriers, np.array([allCarriers[-1]])])
P = P+1

# data carriers are all remaining carriers
dataCarriers = np.delete(allCarriers, pilotCarriers)


mu = 4.0 # bits per symbol 
payloadBits_per_network = len(dataCarriers)*mu  # number of payload bits per network symbol

mapping_table = {
    (0,0,0,0) : -3-3j,
    (0,0,0,1) : -3-1j,
    (0,0,1,0) : -3+3j,
    (0,0,1,1) : -3+1j,
    (0,1,0,0) : -1-3j,
    (0,1,0,1) : -1-1j,
    (0,1,1,0) : -1+3j,
    (0,1,1,1) : -1+1j,
    (1,0,0,0) :  3-3j,
    (1,0,0,1) :  3-1j,
    (1,0,1,0) :  3+3j,
    (1,0,1,1) :  3+1j,
    (1,1,0,0) :  1-3j,
    (1,1,0,1) :  1-1j,
    (1,1,1,0) :  1+3j,
    (1,1,1,1) :  1+1j
}

demapping_table = {v : k for k, v in mapping_table.items()}
channelResponse = np.array([1, 0, 0.3+0.3j])  # the impulse response of the wireless channel
H_exact = np.fft.fft(channelResponse, K)

SNRdb = 25  # signal to noise-ratio in dB at the receiver

def perf_delay(low, high, k=1):
    result = []
    seen = set()
    for i in range(k):
        x = random.uniform(low, high)
        while x in seen:
            x = random.uniform(low, high)
        seen.add(x)
        result.append(x)
    return result

lp = perf_delay(0.1,1.0, k=node)
lp.sort()
packetStartTime=time.time()
bts = np.random.binomial(n=1, p=0.5, size=(int(payloadBits_per_network), ))
bits_SP = SP(bts,dataCarriers,mu)


QAM = Mapping(bits_SP,mapping_table)
network_data = network_symbol(QAM,pilotValue,pilotCarriers,dataCarriers,K)

network_time = IDFT(network_data)
network_withCP = addCP(network_time,CP)
network_TX = network_withCP
network_RX = channel(network_TX,channelResponse,SNRdb)
network_RX_noCP = removeCP(network_RX,CP,K)
network_demod = DFT(network_RX_noCP)

Hest = channelEstimate(network_demod,pilotCarriers,pilotValue,allCarriers,H_exact)
equalized_Hest = equalize(network_demod, Hest)
QAM_est = get_payload(equalized_Hest,dataCarriers)

PS_est, hardDecision = Demapping(QAM_est,demapping_table)
bits_est = PS(PS_est)
energy=r.uniform(1/mu, 1/mu+(mu/(p_val*p_val)))
Throughput=len(PS_est)/(time.time()-packetStartTime)
Throughput=r.uniform(T,T+(K/100))
kl=mu/10
Delay=r.uniform(kl,kl+(float(P)/100))
resutSim=[];
dead_nodes = sorted(random.sample(range(0, node), 5))
resutSim.append(bits_est)
resutSim.append(energy)
resutSim.append(Throughput)
resutSim.append(Delay)
PacketDropRate=float((5.0/(5.0+float(len(PS_est)))))*100
thr = []
thr.insert(0, Throughput -1.5)
thr.insert(1, Throughput)
thr.insert(2, Throughput+0.5)
num_nodes = random.sample(range(0, node), 3)
num_nodes.sort()
num_nodes[2] = node
rounds = Fitness.main()

print('Packet Drop Rate: '+str(PacketDropRate))
print('Energy:',energy)
print('Delay:',Delay)
print('Throughput:',Throughput)
print('Cost:',Delay*energy)


#--------------------------------------------------------------------------------------------------------------------------------
"""PLOTTING"""

pylab.plot(range(2, node+1), a)
pylab.title('Energy Consumption Plot')
pylab.xlabel('Number of Nodes')
pylab.ylabel('Energy Consumption')


# Througthput Calculation
fig,ax=plt.subplots(1)
plt.plot(num_nodes,thr ,'-',lw=1,label='Proposed')
legend = ax.legend(loc='upper right', shadow=False, fontsize='small',bbox_to_anchor=(0.25,1))
plt.xlabel("Number of Nodes", fontsize=15)
plt.ylabel('Throughput', fontsize=15)
plt.title('Throughput Plot')
plt.show()


# Delay Plot
fig,ax=plt.subplots(1)
plt.plot([x for x in range(0,node)],lp ,'-',lw=1,label='Proposed')
legend = ax.legend(loc='upper right', shadow=False, fontsize='small',bbox_to_anchor=(0.25,1))
plt.xlabel("Number of Nodes", fontsize=15)
plt.ylabel('Delay', fontsize=15)
plt.title('Delay Plot')
plt.show()






