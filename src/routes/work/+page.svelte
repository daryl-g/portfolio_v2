<script lang="ts">
	// List of previous experience
	import experiences from '../../lib/data/experiences_list.json';

	// Split by index
	const leftColumn = experiences.experiences.filter((_, index) => index % 2 === 0);
	const rightColumn = experiences.experiences.filter((_, index) => index % 2 !== 0);
</script>

<div class="experience-content">
	<div class="experience-timeline">
		<div class="experience-left">
			{#each leftColumn as experience}
				<div class="{experience.tag}-experience-container experience-container-left">
					<div class="{experience.tag}-year experience-year-left">
						<p>{experience.yearFrom}</p>
						<p>-</p>
						<p>{experience.yearTo}</p>
					</div>
					<div
						class="{experience.tag}-title experience-title-left"
						style="border-color: {experience.colour}"
						style:--experience-colour={experience.colour}
					>
						<h2>{experience.title}</h2>
						<a
							class="company-website"
							href={experience.link}
							target="_blank"
							rel="noopener noreferrer"
							referrerpolicy="no-referrer-when-downgrade"
						>
							<p>{experience.company}</p>
						</a>
					</div>
				</div>
			{/each}
		</div>
		<div class="experience-line"></div>
		<div class="experience-right">
			{#each rightColumn as experience}
				<div class="{experience.tag}-experience-container experience-container-right">
					<div class="{experience.tag}-year experience-year-right">
						<p>{experience.yearFrom}</p>
						<p>-</p>
						<p>{experience.yearTo}</p>
					</div>
					<div
						class="{experience.tag}-title experience-title-right"
						style="border-color: {experience.colour}"
						style:--experience-colour={experience.colour}
					>
						<h2>{experience.title}</h2>
						<a
							class="company-website"
							href={experience.link}
							target="_blank"
							rel="noopener noreferrer"
							referrerpolicy="no-referrer-when-downgrade"
						>
							<p>{experience.company}</p>
						</a>
					</div>
				</div>
			{/each}
		</div>
	</div>
	<div class="experience-controls">
		<div class="cv-redirect">
			<a
				class="cv-button"
				href="https://dgouilard5.wordpress.com/wp-content/uploads/2026/10/hoang-thai-dao-resume.pdf"
				target="_blank"
				rel="noopener noreferrer"
				referrerpolicy="no-referrer-when-downgrade"
			>
				<button type="button">
					<p>View my CV!</p>
					<span class="material-symbols-outlined">arrow_outward</span>
				</button>
			</a>
		</div>
	</div>
</div>

<style>
	.experience-content {
		margin-top: 2.5rem;
		background-color: #0a002bcc;
		border-radius: 20px;
	}

	.experience-timeline {
		display: flex;
		height: 92%;
		margin: 0 0.5rem;
		justify-content: center;
		overflow-y: auto;
	}

	.experience-timeline::-webkit-scrollbar {
		width: 0px;
		background: transparent;
	}

	.experience-timeline {
		scrollbar-width: none;
		-ms-overflow-style: none;
	}

	.experience-line {
		width: 0.3%;
		height: 100%;
		background: linear-gradient(
			180deg,
			#f7768e 0%,
			#e0af68 20%,
			#9ece6a 40%,
			#73daca 60%,
			#7dcfff 80%,
			#bb9af7 100%
		);
		margin: 1rem 2rem;
	}

	.experience-left,
	.experience-right {
		display: flex;
		flex-direction: column;
		gap: 3rem;
		margin-top: 1.5rem;
	}

	.experience-right {
		padding-top: 2.5rem;
	}

	.experience-container-left,
	.experience-container-right {
		display: flex;
		flex-direction: column;
	}

	.experience-year-left,
	.experience-year-right {
		display: flex;
		flex-direction: row;
		margin-bottom: 0.5rem;
		color: #fff;
		font-size: 130%;
		font-weight: 700;
		font-family: 'Source Code Pro', system-ui, sans-serif;
	}

	.experience-title-left,
	.experience-title-right {
		display: flex;
		flex-direction: column;
		width: 270px;
		padding: 0.6rem;
		color: #fff;
		border: 2px solid #c0c0c0;
		border-bottom: none;
		border-radius: 10px;
	}

	.experience-year-left,
	.experience-title-left {
		justify-content: right;
		text-align: right;
	}

	.experience-year-right,
	.experience-title-right {
		justify-content: left;
		text-align: left;
	}

	.experience-title-left h2,
	.experience-title-right h2 {
		font-size: 170%;
		font-weight: 700;
		font-family: 'Open Sans', system-ui, sans-serif;
	}

	.experience-title-left p,
	.experience-title-right p {
		font-size: 110%;
		font-weight: 300;
	}

	.experience-title-left p:hover,
	.experience-title-right p:hover {
		color: var(--experience-colour);
	}

	/* Responsive layout */
	@media (min-width: 768px) {
		.experience-content {
			height: 90dvh;
			width: 90vw;
			margin-inline: auto;
		}
	}
</style>
