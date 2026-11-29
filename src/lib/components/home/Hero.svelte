<script lang="ts">
	// This Hero component is a merger between the previous, simple Intro section
	// and the ShowcaseGrid because the previous Hero section looks very simple imo

	// Custom component
	import TextCarousel from '#lib/components/home/TextCarousel.svelte';
</script>

<div class="spideyman">
	<div class="aggressively-waving-my-hand">
		<span class="material-symbols-outlined">waving_hand</span>
		<TextCarousel />
	</div>
	<div class="a-couple-of-things">
		<p>I solve problems and questions.</p>
		<p>I build solutions and generate insights from data.</p>
	</div>
</div>

<style>
	.spideyman {
		display: flex;
		flex-direction: column;
		justify-content: center;
		align-items: center;
		width: 100%;
		height: 100%;
		padding: 1rem;
	}

	/* Intro section styling */
	.aggressively-waving-my-hand {
		display: flex;
		user-select: none;
	}

	.aggressively-waving-my-hand > span {
		font-size: 3rem;
		color: #bb9af7;
		margin-right: 1.2rem;
	}

	/* Bio */
	.a-couple-of-things {
		display: inherit;
		flex-direction: inherit;
		text-align: center;
		font-family: 'Roboto Slab', sans-serif;
		color: #ff4499;
		font-size: 1.1rem;
		font-weight: 500;
		margin-top: 1rem;
	}

	/* Responsive layout */
	@media (min-width: 768px) {
		.spideyman {
			display: flex;
			flex-direction: column;
		}

		.aggressively-waving-my-hand > span {
			font-size: 5rem;
		}

		.a-couple-of-things {
			font-size: 1.3rem;
		}
	}
</style>
