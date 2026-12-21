import pygame
from math import exp
import random

def perceptron_relu(theta, speed, steering, drift, velocity_angle, s0, s1, s2, s3, s4, s5, s6, s7, s8, weights, bias):
    perceptron_output = sum([
        theta * weights[0],
        speed * weights[1],
        steering * weights[2],
        drift * weights[3],
        velocity_angle * weights[4],
        s0 * weights[5],
        s1 * weights[6],
        s2 * weights[7],
        s3 * weights[8],
        s4 * weights[9],
        s5 * weights[10],
        s6 * weights[11],
        s7 * weights[12],
        s8 * weights[13],
        ])

    perceptron_output += bias

    return max(perceptron_output,0)

def perceptron_sigmoid(perceptron_0, perceptron_1, perceptron_2, perceptron_3, perceptron_4, perceptron_5, perceptron_6, perceptron_7, weights, bias):
    perceptron_return = sum([
        perceptron_0 * weights[0],
        perceptron_1 * weights[1],      
        perceptron_2 * weights[2],
        perceptron_3 * weights[3],
        perceptron_4 * weights[4],
        perceptron_5 * weights[5],
        perceptron_6 * weights[6],
        perceptron_7 * weights[7]])
    
    return (1/(1+exp(-(perceptron_return + bias))))

def make_weights():
    num_relu = 8
    num_sigmoid = 4
    weights_relu = []
    weights_sigmoid = []

    for j in range(num_relu):
        weights_relu.append([])
        for _ in range(14):
            weights_relu[j].append(random.uniform(-1,1))

    for k in range(num_sigmoid):
        weights_sigmoid.append([])
        for _ in range(8):
            weights_sigmoid[k].append(random.uniform(-1,1))

    bias_relu = [random.uniform(-1, 1) for _ in range(8)]
    bias_sigmoid = [random.uniform(-1, 1) for _ in range(4)]
    
    return weights_relu, weights_sigmoid, bias_sigmoid, bias_relu

def get_keys(state, weights_relu, weights_sigmoid, bias_sigmoid, bias_relu):
    relu_values = []
    sigmoid_values = []


    inputs = [state["theta"],
        state["speed"],
        state["steering"],
        state["drift"],
        state["velocity_angle"],
        *[s / 1050 for s in state["sensors"]],
        ]

    output = {
        pygame.K_w: False,
        pygame.K_a: False,
        pygame.K_s: False,
        pygame.K_d: False
    }

    for i in range(len(weights_relu)):
        relu_values.append(perceptron_relu(*inputs, weights_relu[i], bias_relu[i]))
    for j in range(len(weights_sigmoid)):
        sigmoid_values.append(perceptron_sigmoid(*relu_values,weights_sigmoid[j],bias_sigmoid[j]))
    

    output[pygame.K_w] = sigmoid_values[0] > 0.5
    output[pygame.K_a] = sigmoid_values[1] > 0.5
    output[pygame.K_s] = sigmoid_values[2] > 0.5
    output[pygame.K_d] = sigmoid_values[3] > 0.5
   # {'x': 88.0, 'y': 310.0, 'theta': 1.5707963267948966, 'speed': 0.0, 'steering': 0.0, 'drift': 0.0, 
   # 'velocity_angle': 1.5707963267948966, 'sensors': [51, 57, 72, 132, 1050, 144, 78, 60, 54], 'score': 6}

    return output

