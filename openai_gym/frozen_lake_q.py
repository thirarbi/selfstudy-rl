# Guide: https://www.youtube.com/watch?v=ZhoIgo3qqLU&list=PL58zEckBH8fCt_lYkmayZoR9XfDCW9hte&index=2

import gymnasium as gym

def run():
    env = gym.make('FrozenLake-v1', map_name="8x8", is_slippery=True, render_mode="human")

    state = env.reset()[0]  # States: 0 to 63
    terminated = False      # Terminal states (fail/win)
    truncated = False       # Set max actions

    while (not terminated and not truncated):
        action = env.action_space.sample() # [0:left, 1:down, 2:right, 3:up]
        new_state, reward, terminated, truncated, _ = env.step(action)
        state = new_state

    env.close()

if __name__ == '__main__':
    run()