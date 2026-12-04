<script lang="ts">
	import cards from '#lib/data/handbook_v1.json';

	// List of cards
	type CardImage = { src: string; alt: string };

	// Custom component
	import Expander from '#lib/components/Expander.svelte';
</script>

<Expander
	header={'Scouted Handbook v1'}
	subheader={'2018'}
	bgColour={'#393938'}
	headerColour={'#fff'}
	subheaderColour={'#c0c0c0'}
>
	<div class="handbook-v1">
		<section class="handbook-v1-header">
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/12/scoutreports-logo.png"
				alt="The logo of Talking Tactics' predecessor page, The Scouting Reports"
			/>
			<div class="actual-header">
				<h3>Scouting Handbook</h3>
				<p>Vol. 1</p>
			</div>
		</section>
		<section class="graphics-section">
			<h2>Player Cards</h2>
			<div class="images-carousel">
				{#each cards as card}
					<img src={card.src} alt={card.alt} />
				{/each}
			</div>
		</section>
		<section class="pdf-viewer">
			<h2>Scouting Handbook v1 (in Vietnamese)</h2>
			<iframe
				src="https://drive.google.com/file/d/1xn1qP-4kgZj5XqxaKtW0FW7Ym-QDGdIi/preview"
				title="Scouting Handbook v1"
				loading="lazy"
				allow="fullscreen"
			></iframe>
		</section>
	</div>
</Expander>

<style>
	.handbook-v1 {
		height: fit-content;
		display: flex;
		flex-direction: column;
		gap: 1rem;
		justify-content: center;
		align-items: center;
		color: #c0c0c0;
	}

	.handbook-v1-header {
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

	.pdf-viewer {
		width: 100%;
		max-height: 80dvh;
		overflow: hidden;
	}

	.pdf-viewer h2 {
		margin-bottom: 0.5rem;
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 600;
		font-size: 1.5rem;
		text-align: center;
	}

	.pdf-viewer iframe {
		display: block;
		width: 100%;
		height: 75dvh;
		border: 0;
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
