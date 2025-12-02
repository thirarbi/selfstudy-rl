# Markov Decision Process

## The Finite Markov Decision Process

MDPs are a classical formalization of sequential decision making, where actions influence not just the immediate rewards, but also its subsequent situations, or state, and through those future rewards. Thus MDPs involve *delayed* rewards and the  need to trade off immediate and delayed reward.

In bandit problems we estimated values of $q_*(a)$ of each action $a$, in MDPs, we estiamte the value $q_*(s,a)$ of each action $a$ and state $s$, or we estimate the value $v_*(s)$ of eaach state given the optimal action selections.

MDPs are a mathematically idealized form of the RL problem for which precise theoritical statements can be made.

### ⬜ The Agent-Environment Interface

The learner and the decision maker is called the *agent*. The thing that it interacts with, comprising everything outside of the agent is called the *environment*.

![image(3).png](image(3).png)

At each time step $t$ the agent receives some representation of the 

- Environment’s state $S_t \in \mathcal{S}$, and on that basis
- selects an *action* $A_t \in \mathcal{A}(s)$,
- one *reward $R_{t+1} \in \mathcal{R} \subset \R$* and finds itself in
- a new state $S_{t+1}$.

$$
S_0, A_0, R_1, S_1, A_1, R_2...
$$

In a *finite* MDP, the sets of states, actions, and rewards all have finite number of elements. In this case, random variables $R_t$ and $S_t$ have well defined discrete probability distirbutions dependent only on the preceding state and action.

$$
p(s',r|s,a) \ \dot=\ \text{Pr}\{ S_{t-1}=s, A_{t-1}=a \}
$$

The function $p$ defines the *dynamics* of the MDP. The dot over the equal sign reminds us that it is a definition rather than a fact that follows from previous definitions. The $'|'$ is to remind us that it is condiitonal probability.

In Markov Decision Process, the probabilities given by $p$ completely characterizes the environment’s dynamics; the probability of each possible value for $S_T$ and $R_t$ depends on the immediately preceding state and action. This is best viewed as a restriction on the *state*.

The state must include information about all aspects of the past agent-environment interaction that make a difference fo rthe future. If it does, then the state is said to have the ***Markov Property.***

### Flexibility of the MDP

> Time steps need not refer to fixed intervals of real time, but also to arbitrary successive stages of decision making and acting.
> 

It proposes that whatever the details of the sensory, memory, and control apparatus, and whatever objective one is trying to achieve, any problem of learning goal-directed behavior can be reduced to three signals passing back and forth between an agent and its environment: one signal to represent the choices made by the agent (the actions), one signal to represent the basis on which the choices are made (the states), and one signal to define the agent’s goal (the rewards).

### ⬜ Goals and Rewards

In RL, the purpose of the agent is formalized in the *reward* signal, passing from the environment to the agent. For each time step, the reward is a simple number $R_t \in \R$. Informally, the agent’s goal is to maximize the total amount of reward it receives, which means maximizing not the immediate reward, but cummulative reward in the long run.

> *The Reward Hypothesis:*
> 
> 
> That all of what we mean by goals and purposes can be well thought of as
> the maximization of the expected value of the cumulative sum of a received
> scalar signal (called reward).
> 

The inputs of these rewards can be very well be the one to *accelerate* the completion task by rewarding negative tasks for every extra step it takes.

In particular, the reward signal is not the place to impart to the agent prior knowledge about how to achieve what we want it to do. 

For example, a chess-playing agent should be rewarded only for actually winning, not for achieving subgoals such as taking its opponent’s pieces or aining control of the center of the board. Because if the subgoals are rewarded, the agents might find a way to take the opponent’s pieces at the cost of winning the game.

> The reward signal is your way of communicating to the agent on the *what* you want **achieved, not *how* you want it achieved.
> 

### ⬜ Returns and Episodes

In-general, we want to maximize the expected return of a reward. Denoted as $G_t$, its defined as some specific function of the reward sequence. The simplest example is:

$$
G_t=R_{t+1}+R_{t+2}+...+R_T
$$

This approach makes sense if agent-environment acts in ***Episodes***; its interaction breaks naturally into sub-sequences.

Each episode ends in a special syaye called the *terminal state*, followed bya  reset to the standard starting state or ending in different ways, such as winning or loosing. The next episode begins regardless of how the last episode ended.

Tasks of this kind are called *episodic tasks*. The set of all states plus the terminal state is denoted $\mathcal{S}^+$, the time termination $T$ is a random variable that normally varies from episode to episode.

The other kind of tasks  where the agent-environment interaction does not break naturally into episodes, but goes on continually without limit is called ***Continouing Tasks***. The return formulation is problematic because the final time step would be $T=\infin$, and the return couldeasily be infinite.

### ⬜ **Discounting**

The agent tries to select actions $A_t$ so that the sum of the discounted rewards it receives over the future is maximized. The *discounted return:*

$$
G_t=R_{t+1}+\gamma R_{t+2}+\gamma^2R_{t+3}+...=\sum^\infin_{k=0}\gamma^kR_{t+k+1}
$$

where $0\leq \gamma \leq1$ is called the *discount rate.* If $\gamma <1$, the infinite value becomes finite so long that the reward sequence $\{R_k\}$ is bounded. From 0 to 1, the agent is either *myopic* or *far-sighted.*

Returns at successive time steps are related to each other in a way thats important for the theory and algorithm for RL. We can denote them also as:

$$
G_t=R_{t+1}+\gamma G_{t+1}
$$

This works for all time steps $t<T$, even if termination occurs at $t+1$, provided we define $G_T=0$.

Example, if the reward is constant $+1$, then the return is

$$
G_t=\sum^\infin_{k=0}\gamma^k=\frac{1}{1-\gamma}
$$

---

![image.png](image.png)

---

### Unified Notation for Episodic and Continuing Tasks

Lets consider that a task is both an Episodic and Continuous kind. It is therefore useful to to establish one notation that enables us to talk precisely about both cases. 

The state represenation at time $t$ and episode $i$ is $S_{t,i}$, similar for both Rewards, Policy, and Time.

However, we don’t actually need to distinguish between different episodes because we’ll either always considering a particular episode, or stating something that is true for all episodes.

![image(2).png](image(2).png)

Here, we can write that

$$
G_T\dot{=}\sum^T_{k=t+1}\gamma^{k-t-1}R_k
$$

including the possibility that $T=\infin$ or $\gamma=1$ (but not both).

### Policies and Value Functions

Almost all reinfrocement learning algorithms involve estimating *value functions*, which are functions of states (or of state action paris) that estimate *how good* it is the the agent to be in a given state (or how good it is to perform a given action in a given state). The notion of “how good” is defined in terms of future rewards the agent can expect to receive in the future depend on what actions it will take. Accordingly, value functions are defined with respect to particular ways of acting, called *policies.*

**Policy —** is a mapping from states to probabilities of selecting each possible action. 

If the agent is following policy $\pi$ at time $t$, then $\pi(a|s)$ is the probability that $A_t=a$ if $S_t=s$. The “$|$” is a reminder that it defines a probability distribution over $a\in\mathcal{A}(s)$ for each $s\in\mathcal{S}$. Reinforcement Learning methods specify how the agent’s policy is changed as a result of its experience.

The *value function* of a state $s$ under the policy $\pi$ is denoted $v_\pi(s)$, is the expected return when starting in *s* and following function $\pi$. Formally, for MDPs, this can be defined as

$$
v_\pi(s)\dot{=}\mathbb E_\pi[G_t|S_t=s]=\mathbb E_\pi \bigg[ \sum^\infin_{k=0}\gamma^kR_{t+k+1}\biggr| S_t=s \bigg], \text{for all } s\in\mathcal{S}
$$

where $\mathbb{E}_\pi[.]$ denotes the expected value of a random variable given that the agent followes policy $\pi$ and $t$ is any time step. Note that the value of the terminal state is always zero. We call the function $v_\pi$ the *state-value function for policy $\pi$.*

Similarly, we define the value of taking action $a$ in state $s$ under a policy $\pi$, denoted $q_\pi(s,a)$, as the expected return starting from $s$ taking the action $a$ and following policy $\pi$:

$$
q_\pi(s,a)=\dot{=}\mathbb{E}_\pi[G_t|S_t=s,A_t=a]\mathbb = E_\pi \bigg[ \sum^\infin_{k=0}\gamma^kR_{t+k+1}\biggr| S_t=s,A_t=a \bigg]
$$

We call $q_\pi$ the *action-value function for policy $\pi$.*

| **Feature** | **State-Value Function ($Vπ(s)$)** | **Action-Value Function ($Qπ(s,a)$)** |
| --- | --- | --- |
| **Name** | **V-function** or State Value Function | **Q-function** or State-Action Value Function (Quality Function) |
| **Input** | **State** $s$ | **State** ($s$) **and an Action** ($a$) |
| **Meaning** | The **expected return** (cumulative discounted reward) starting from state $s$ and *then* following policy $\pi$ thereafter. | The **expected return** starting from state $s$, taking the specific action $a$, and *then* following policy $\pi$ thereafter. |
| **Formula** | $\mathbb E_\pi \bigg[ \sum^\infin_{k=0}\gamma^kR_{t+k+1}\biggr| S_t=s \bigg]$ | $E_\pi \bigg[ \sum^\infin_{k=0}\gamma^kR_{t+k+1}\biggr| S_t=s,A_t=a \bigg]$ |
| **Purpose** | **Evaluate** the **goodness of a state**. Used in *Policy Evaluation* (model-based methods like Policy Iteration). | **Guide action selection** and **evaluate the goodness of an action** in a state. Used in *Control* (model-free methods like Q-Learning and SARSA). |

### 🎲 Monte-Carlo Methods

These value functions $v_\pi,q_\pi$ can be estimated from experience.

**Monte-Carlo Methods** are estimation methods where they involve averaging over many ranbdom samples of actual returns. If there are very many states however, it may not be practical to keep separate averages for each states individually. So instead, the agent would have to maintain $v_\pi$ and $q_\pi$ as parametrizied functions (with fewer parameters than states) and adjusts the parameters to better match the observed returns. This can also produce accurate estimates although much depends on the nature of the natura of the parametirized function approximator.

### 🔔 The Bellman Equation

For any policy $\pi$ and and state $s$, the following consistency condition holds between the value $s$ and the value of its possible successor states:

$$
v_\pi(s)=\sum_a\pi(a|s)\sum_{s',r}p(s',r|s,a)\big[ r+\gamma_\pi(s') \big], \text{for all }s\in\mathcal{S}
$$

Where it is implicit that the actions $a$ are taken from the set $\mathcal{A}(s)$ so that the next state $s'$ are taken from the set $\mathcal{S}$ and that the rewards $r$ are from set $\mathcal{R}$.

The **Bellman Equation** expresses a relationship between the value of a state and the valus of its successor states. It states that:

> The value of the start state must equal the *discounted* value of the expected next state, plus the reward along the way.
> 

The Bellman Equation averages over all possibilities, weighting each by its probability of occuring.

## Optimal Policies and Optimal Value Functions

A Policy $\pi$ is defined to be better than or equal to policy $\pi'$ if its expected return is greater than or equal to that of$\pi'$ for all states. In otherwords,

$$
\pi \geq\pi'\text { if and only if }v_\pi(s)\geq v_\pi'(s) \text{ for all } s\in\mathcal{S}
$$

This is an *optimal policy*. Denoted by $\pi_*$ with its *optimal state-value function* $v_*$. Thus, we can write $q_*$ in terms of $v_*$ as follows:

$$
q_*(s,a)=\mathbb{E}[R_{t+1}+\gamma v_*(S_{t+1})\ | \ S_t=s,A_t=a]
$$

### The Bellman Optimality Equation

The Bellman equation for $v_*$ can be written in a way without reference to any specific policy while still upholding its consistency condition.

$$
v_*(s)=\max_a\sum_{s',r}p(s',r|s,a)[r+\gamma v_*(s')]
$$

$$
q_*(s)=\sum_{s',r}p(s',r|s,a)[r+\gamma \max_{a'}q_*(s',a')]
$$

![Backup Diagrams for $v_*$ and $q_*$](image(1).png)

Backup Diagrams for $v_*$ and $q_*$

The Bellman Equation is actually a *system of equations,* one for each state. So if there are $n$ states, then there are $n$ equations in $n$ unknowns.

Once one has $v_*$ , it is relatively easy to determine an optimal policy. For each state $s$, there will be one or more actions at which the maximum is obtained in the Bellman optimality equation. 

Any policy that assigns nonzero probability only to these actions is an optimal policy. You can think of this as a **One-step search —** If you have the optimal value function, $v_*$, then the actions that appear best after a one-step search will be optimal actions. Another way of saying this is that any policy that is greedy with respect to the optimal evaluation function $v_*$ is an optimal policy.

> The term **greedy** is used in computer science to describe any search or decision procedure that selects alternatives based only on local or immediate considerations, without considering the possibility that such a selection may prevent future access to even better alternatives. Consequently, it describes policies that select actions based only on their short-term consequences
> 

Having $q_*$ makes choosing optimal actions even easier. With $q_*$, the agent does not even have to do a one-step-ahead search: for any state s , it can simply find any action that maximizes  $q_*(s,a)$. The action-value function e↵ectively caches the results of all one-step-ahead searches. It provides the optimal expected long-term return as a value that is locally and immediately available for each state–action pair. Hence, at the cost of representing a function of state–action pairs, instead of just of states, the optimal action-value function allows optimal actions to be selected without having to know anything about possible successor states and their values, that is, without having to know anything about the environment’s dynamics.

## Optimality & Approximation

In-reality, even with a complete and accurate model of the environment’s dynamics, its usually not possible to simply compute an optimal policy by solving the Bellman optimality equation. Our framing of the reinforcement learning problem forces us to settle for approximaitons. In approximating optimal behavior, there may be many states that the agent faces with such a low probability that selecting suboptimal actions for them has little impact on the amount of reward the agent receives.

**Next: [Dynamic Programming](https://www.notion.so/Dynamic-Programming-2a492e1700d080ceaf3bcbb78ff1e0c1?pvs=21)**