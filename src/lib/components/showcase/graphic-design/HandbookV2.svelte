<script lang="ts">
	import cards from '#lib/data/handbook_v2.json';

	// List of images
	type CardImage = { src: string; alt: string };
	type CardSection = { title: string; images: CardImage[] };
	const sections: CardSection[] = [
		{ title: 'Title Card - Variant 1', images: cards.titleVariant1 },
		{ title: 'Title Card - Variant 2', images: cards.titleVariant2 },
		{ title: 'Info Card', images: cards.info },
		{ title: 'Stats Card', images: cards.stats }
	];

	// Custom component
	import Expander from '#lib/components/Expander.svelte';
</script>

<Expander
	header={'Scouted Handbook v2'}
	subheader={'2019'}
	bgColour={'#2b5d30'}
	headerColour={'#fff'}
	subheaderColour={'#c0c0c0'}
>
	<div class="handbook-v2">
		<section class="handbook-v2-header">
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/image_2024-12-23_133617789.png"
				alt="My blog, Talking Tactics,'s logo"
			/>
			<div class="actual-header">
				<h3>Scouting Handbook</h3>
				<p>Vol. 2</p>
			</div>
		</section>
		<section class="graphics-section">
			{#each sections as section}
				<h2>{section.title}</h2>
				{#if section.title === 'Stats Card'}
					<p>
						Note: Green = Defensive stats, Blue = Passing/Chance creation stats, Red = Attacking
						stats
					</p>
				{/if}
				<div class="images-carousel">
					{#each section.images as image}
						<img src={image.src} alt={image.alt} />
					{/each}
				</div>
			{/each}
		</section>
	</div>
</Expander>

<style>
	.handbook-v2 {
		display: flex;
		flex-direction: column;
		gap: 1rem;
		justify-content: center;
		align-items: center;
		color: #6fcd6c;
	}

	.handbook-v2-header {
		width: 50%;
		height: 70px;
		display: flex;
		flex-direction: row;
		justify-content: center;
		margin: 1rem;
		gap: 1rem;
	}

	.actual-header {
		display: flex;
		flex-direction: column;
		align-items: center;
		font-family: 'Open Sans', system-ui, sans-serif;
	}

	.actual-header h3 {
		font-weight: 600;
		font-size: 1.5rem;
	}

	.actual-header p {
		font-weight: 400;
	}

	.graphics-section {
		width: 95%;
		display: flex;
		flex-direction: column;
		gap: 1rem;
		font-family: 'Roboto Slab', 'Open Sans', system-ui, sans-serif;
		text-align: center;
	}

	.graphics-section h2 {
		font-weight: 600;
		font-size: 1.5rem;
	}

	.images-carousel {
		width: 100%;
		display: flex;
		flex-direction: row;
		gap: 1rem;
		margin-inline: auto;
		overflow-x: auto;
	}

	@media (min-width: 480px) {
		.images-carousel img {
			flex: 0 0 auto;
			width: auto;
			height: auto;
			max-height: 18rem;
			object-fit: contain;
		}
	}
</style>
