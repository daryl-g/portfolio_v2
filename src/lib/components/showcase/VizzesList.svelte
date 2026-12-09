<script lang="ts">
	import vizzes from '#lib/data/vizzes_list.json';
</script>

<div class="an-actual-museum">
	{#each vizzes as viz}
		<div class="framing-the-{viz.tag} frames-are-expensive">
			<div class="things-inside-the-frames">
				{#each viz.imgs as image}
					<img src={image.src} alt={image.alt} />
				{/each}
			</div>
			<h3>{viz.title}</h3>
			<p>{viz.desc}</p>
		</div>
	{/each}
</div>

<style>
	.an-actual-museum {
		width: 95%;
		margin-inline: auto;
		display: grid;
		grid-template-columns: repeat(2, 1fr);
		grid-template-rows: auto;
		margin: 1rem 0 1rem 2rem;
	}

	.frames-are-expensive {
		width: 90%;
		height: 80%;
		display: flex;
		flex-direction: column;
		gap: 0.5rem;
		margin-inline: auto;
		color: #fff;
	}

	.frames-are-expensive h3 {
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 600;
		font-size: 1.45rem;
	}

	.frames-are-expensive p {
		font-family: 'Inter', system-ui, sans-serif;
		font-weight: 300;
		font-size: 1rem;
	}

	.things-inside-the-frames {
		width: 100%;
		display: flex;
		flex-direction: row;
		gap: 0.5rem;
		overflow-y: auto;
		background-color: #0a002b;
	}

	.things-inside-the-frames img {
		width: auto;
		max-height: 35rem;
		object-fit: contain;
	}

	@media (max-width: 768px) {
		.an-actual-museum {
			grid-template-columns: auto;
			margin-left: 0;
		}
	}
</style>
