import flax.nnx as nnx
import jax
import jax.numpy as jnp


class MLP(nnx.Module):
    def __init__(self, din: int, dmid: int, dout: int, *, rngs: nnx.Rngs):
        self.linear1 = nnx.Linear(din, dmid, rngs=rngs)
        self.linear2 = nnx.Linear(dmid, dout, rngs=rngs)

    def __call__(self, x: jax.Array):
        return self.linear2(nnx.leaky_relu(self.linear1(x)))


@nnx.jit
def loss_fn(m: MLP, x: jax.Array, y: jax.Array):
    y_pred = m(x)
    return jnp.mean(jnp.sum((y_pred - y) ** 2, axis=-1))
