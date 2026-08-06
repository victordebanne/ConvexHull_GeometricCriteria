import random as r
import matplotlib.pyplot as plt
import math as m
import time

#r.seed(1)

class Canva():
    def __init__(self, size):
        self.size = size
        self.points = []
        for i in range(size):
            p = [r.uniform(0, 10), r.uniform(0, 10)]    
            self.points.append(p)
            
        self.polar = []
        self.C = None
            
    def display_points(self):
        for i in range(self.size):
            plt.scatter(self.points[i][0], self.points[i][1], s = 10, color = "black")
              
    def convex_contour(self):
        #on choisit un centre O
        #exemple moyenne des coordonnées de 3 premiers points
        #orthocentre 
        #barycentre etc...
        
        O = [0, 0]
        for i in range(3):
            for j in range(2):
                O[j] += self.points[i][j]/3
                
        #on donne les coordonnées polaires de chaque point 
        #par rapport à 0 et on les trie par angle [0, 2pi]
        
        #on mémorise le point le plus éloigné de 0. ce point apparient au contour
        r_max = - float("inf")
        index_max = 0
        for i in range(self.size):
            r_ = ((self.points[i][1] - O[1])  ** 2 + (self.points[i][0] - O[0])  ** 2) ** 0.5
            if r_ > r_max :
                r_max = r_
                index_max = i
            theta = m.atan2(self.points[i][1] - O[1], self.points[i][0] - O[0]) 
            self.polar.append([r_, theta, i])
 
        #on réordonne les théta à partir du point 0 : index_max
        index_max_theta = self.polar[index_max][1]
        for i in range(self.size):
            self.polar[i][1] -= index_max_theta
            if self.polar[i][1] < 0 : 
                self.polar[i][1] += 2 * m.pi
                
        self.polar.sort(key = lambda x : x[1])
            
        #======================
        #début de l'algorithme:
        #======================
        #les deux premiers point est directement validé
    
        self.C = [self.polar[0], self.polar[1], self.polar[2]] #le contour
        
        index = 2
        while True:
            cor = 0
            if index == 0 : 
                cor = 2 * m.pi
            #critère
            r_0 = self.C[-3][0] 
            r_1 = self.C[-2][0] 
            r_2 = self.C[-1][0]
            theta_0 = self.C[-3][1]  
            theta1 = self.C[-2][1] - theta_0  + cor
            theta2 = self.C[-1][1] - theta_0  + cor
            alpha = (r_0 * r_1 * m.sin(theta1))/(r_0 * m.sin(theta2) - r_1 * m.sin(theta2 - theta1))
            
            #critère de rencontre
            if r_0 < r_1 * m.cos(theta1):
                if theta2 >= m.asin((r_1 * m.sin(theta1)) / m.sqrt(r_1 * (r_1 - 2 * r_0 * m.cos(theta1)) + r_0 ** 2)):
                    alpha = float("inf")
            else : 
                if theta2 >= m.pi - m.asin((r_1 * m.sin(theta1)) / m.sqrt(r_1 * (r_1 - 2 * r_0 * m.cos(theta1)) + r_0 ** 2)):
                    alpha = float("inf")
                
        
            #si le critère est respecté (convexe)
            if r_2 < alpha : 
                index += 1
                index = index % self.size
                if index == 1 :
                    break
                self.C.append(self.polar[index])
                     
            #sinon, concave
            else : 
               self.C.pop(-2)
          
               if len(self.C) < 3 : 
                   index += 1
                   index = index % self.size
                   if index == 1 :
                       break
                   self.C.append(self.polar[index])
              
            #---display---
            if index % 10 == 0:
                plt.scatter(O[0], O[1], s = 100, color = "red")
                self.display_points()
                self.display_countour()
                plt.show()
            
    def display_countour(self):
        for i in range(1, len(self.C)):
            x1 = self.points[self.C[i - 1][2]][0]
            x2 = self.points[self.C[i][2]][0]
            y1 = self.points[self.C[i - 1][2]][1]
            y2 = self.points[self.C[i][2]][1]
            plt.plot([x1, x2], [y1, y2], color = "red")
        
       
C = Canva(220)

C.convex_contour()
C.display_points()
C.display_countour()
plt.show()


