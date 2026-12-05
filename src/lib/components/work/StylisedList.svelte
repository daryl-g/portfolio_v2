<script lang="ts">
	// List of previous experience
	import experiences from '#lib/data/experiences_list.json';

	// Split by index
	const leftColumn = experiences.experiences.filter((_, index) => index % 2 === 0);
	const rightColumn = experiences.experiences.filter((_, index) => index % 2 !== 0);

	// Custom component
	import Divider from '../Divider.svelte';
</script>

<div class="too-beeg-to-fit-the-screen">
	<div class="i-did-something-or-at-least-i-hoped-i-did-left">
		{#each leftColumn as work}
			<div class="if-the-year-isnt-already-big-enough">
				<h2 class="when-was-this">{work.yearFrom} - {work.yearTo}</h2>
			</div>
			<div class="who-paid-me-and-what-i-did-for-them">
				<h3 class="what-i-did">{work.title}</h3>
				<a
					href={work.link}
					target="_blank"
					rel="noopener"
					referrerpolicy="no-referrer-when-downgrade"
				>
					<h2 class="who-paid-me" style="color: {work.colour}; border-top: 4px solid {work.colour}">
						{work.company}
					</h2>
				</a>
			</div>
		{/each}
	</div>
	<div class="i-did-something-or-at-least-i-hoped-i-did-right">
		{#each rightColumn as work}
			<div class="if-the-year-isnt-already-big-enough">
				<h2 class="when-was-this">{work.yearFrom} - {work.yearTo}</h2>
			</div>
			<div class="who-paid-me-and-what-i-did-for-them">
				<h3 class="what-i-did">{work.title}</h3>
				<a
					href={work.link}
					target="_blank"
					rel="noopener"
					referrerpolicy="no-referrer-when-downgrade"
				>
					<h2
						class="who-paid-me"
						style="color: {work.colour} ; border-top: 4px solid {work.colour}"
					>
						{work.company}
					</h2>
				</a>
			</div>
		{/each}
	</div>
</div>

<style>
	.too-beeg-to-fit-the-screen {
		display: flex;
		flex-direction: row;
		gap: 2rem;
		width: 80%;
		height: 100%;
		margin-inline: auto;
		overflow-y: scroll;
	}

	.i-did-something-or-at-least-i-hoped-i-did-left,
	.i-did-something-or-at-least-i-hoped-i-did-right {
		width: 50%;
		display: flex;
		flex-direction: column;
		gap: 1rem;
		margin: 1rem 0;
	}

	.i-did-something-or-at-least-i-hoped-i-did-right {
		margin-top: 4rem;
	}

	.who-paid-me-and-what-i-did-for-them {
		display: flex;
		flex-direction: column;
		gap: 0.8rem;
		text-align: center;
		margin-bottom: 0.2rem;
	}

	.who-paid-me {
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 600;
		font-size: clamp(1.1rem, 2dvw, 1.4rem);
		padding-top: 0.3rem;
	}

	.what-i-did {
		color: #fff;
		font-family: 'Inter', system-ui, sans-serif;
		font-weight: 500;
		font-size: clamp(0.9rem, 2dvw, 1.2rem);
		padding-top: 0.5rem;
		border: 2px solid #c0c0c0;
		border-bottom: none;
		border-top-left-radius: 10px;
		border-top-right-radius: 10px;
	}

	.if-the-year-isnt-already-big-enough {
		display: flex;
		flex-direction: row;
		justify-content: center;
		margin-bottom: -0.5rem;
	}

	.when-was-this {
		color: #fff;
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 600;
		font-size: clamp(1.1rem, 2dvw, 1.4rem);
	}

	@media (min-width: 768px) {
		.too-beeg-to-fit-the-screen {
			align-items: center;
		}

		.i-did-something-or-at-least-i-hoped-i-did-left {
			margin-top: -4rem;
		}
	}
</style>
