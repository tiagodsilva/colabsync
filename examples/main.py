import flax.nnx as nnx
import jax

from colabsync.models import MLP, loss_fn


def main(seed: int = 42):
    print(jax.devices())

    rngs = nnx.Rngs(seed)
    bs = 32
    din = 2
    dout = 2

    m = MLP(2, 10, 2, rngs=rngs)

    x = jax.random.normal(rngs(), (bs, din))
    y = 2 * x + jax.random.normal(rngs(), (bs, dout)) * 0.1

    print(loss_fn(m, x, y))


if __name__ == "__main__":
    main()
