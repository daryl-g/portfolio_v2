<script lang="ts">
	// Lists
	const greetings: [string, string, string] = ['Hi!', 'Hallo!', 'Xin chào!'];
</script>

<div class="thingy-that-goes-up-and-down" aria-label="Many ways to say hi!">
	<div class="spinning-thingies" aria-hidden="true">
		{#each [...greetings, greetings[0]] as greeting}
			<p>{greeting}</p>
		{/each}
	</div>
</div>

<style>
	/* Greetings carousel */
	.thingy-that-goes-up-and-down {
		height: 3em;
		overflow: hidden;
	}

	.spinning-thingies p {
		margin: 0;
		line-height: 1.2em;
		animation: greeting-carousel 9s infinite;
		font-family: 'Tilt Neon', sans-serif;
		font-size: 3em;
		color: #bb9af7;
		font-weight: 500;
	}

	/* Carousel animation */
	@keyframes greeting-carousel {
		0%,
		20% {
			transform: translateY(0);
		}
		25%,
		45% {
			transform: translateY(-1.2em);
		}
		50%,
		70% {
			transform: translateY(-2.4em);
		}
		75%,
		100% {
			transform: translateY(-3.6em);
		}
	}

	@media (prefers-reduced-motion: reduce) {
		.spinning-thingies p {
			animation: none;
		}
	}

	@media (min-width: 767px) {
		.thingy-that-goes-up-and-down {
			height: 6em;
		}

		.spinning-thingies p {
			font-size: 5em;
		}
	}
</style>
